#!/usr/bin/env python3
"""forge-gate.py — ForgeOS fail-loud gate/phase compliance verifier (WI-012).

Verifies that a ForgeOS-bound project's declared SDLC state is backed by
Quality Gate Records at work/gates/ (WI-011), and generates the
PROJECT-STATE.md State Block from that evidence.

Usage:
    python forge-gate.py --project <path> [--refresh] [--json] [--quiet]
                         [--max-lite-files N]

Exit codes:
    0   compliant
    1   violation(s) found — fail loud
    2   marginal — Product Owner decision required ("no surprises")
    3   usage / environment error

Python 3.8+, standard library only, POSIX and Windows.

Related Work Items: WI-011 (record format), WI-012 (this script),
WI-013 (Lite Lane thresholds + marginal rule), WI-014 (Hermes hook).
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CANONICAL_PHASES = ["Specify", "Design", "Develop", "Verify", "Release", "Operate", "Improve"]
STATES_BEGIN = "<!-- forge-gate:state-block BEGIN"
STATES_END = "<!-- forge-gate:state-block END"
LITE_FILE_THRESHOLD = 10  # WI-013 default; override with --max-lite-files
SOURCE_DIRS = ("src", "app", "backend", "frontend", "lib")
NONTRIVIAL_EXCLUDE = {".gitkeep", "readme.md"}
GIT_EXTENSIONS = {
    ".py", ".ps1", ".psm1", ".js", ".ts", ".tsx", ".jsx", ".cs", ".go", ".rs",
    ".java", ".rb", ".php", ".c", ".h", ".cpp", ".sh", ".bash", ".sql",
}


class Result:
    def __init__(self):
        self.violations = []
        self.marginals = []
        self.warnings = []
        self.state = {}

    @property
    def exit_code(self):
        if self.violations:
            return 1
        if self.marginals:
            return 2
        return 0


# --------------------------------------------------------------------------
# front matter / record parsing (stdlib-only, deliberately not full YAML)
# --------------------------------------------------------------------------

def parse_front_matter(text):
    """Return (dict, body) for a leading --- delimited block, or ({}, text)."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return {}, text
    meta, body_start = {}, None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            body_start = i + 1
            break
        m = re.match(r"^([A-Za-z_-]+)\s*:\s*(.*)$", line)
        if m:
            key, val = m.group(1).lower(), m.group(2).strip()
            if val.startswith("[") and val.endswith("]"):
                items = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
                meta[key] = items
            else:
                meta[key] = val.strip("'\"")
    if body_start is None:
        return {}, text
    return meta, "\n".join(lines[body_start:])


def parse_date(value):
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except (ValueError, TypeError):
            continue
    return None


def is_placeholder(value):
    return not value or re.search(r"<[^>]+>", value)


# --------------------------------------------------------------------------
# project inspection
# --------------------------------------------------------------------------

def load_gate_records(project):
    """Parse work/gates/*.md gate records and the optional legacy exemption."""
    gates_dir = project / "work" / "gates"
    records, exemption = [], None
    if not gates_dir.is_dir():
        return records, exemption
    for path in sorted(gates_dir.glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8", errors="replace"))
        if meta.get("type", "").lower().replace("_", "-") == "legacy-exemption":
            exemption = {"file": path, "meta": meta, "body": body}
            continue
        if "gate" in meta:
            records.append({"file": path, "meta": meta, "body": body})
    return records, exemption


def passed_gates(records):
    """Latest passed record per canonical phase."""
    latest = {}
    for rec in records:
        gate = str(rec["meta"].get("gate", "")).strip().capitalize()
        if gate not in CANONICAL_PHASES:
            continue
        if str(rec["meta"].get("status", "")).lower() != "passed":
            continue
        d = parse_date(str(rec["meta"].get("date", "")))
        cur = latest.get(gate)
        if cur is None:
            latest[gate] = rec
        else:
            cur_d = parse_date(str(cur["meta"].get("date", "")))
            if d and (cur_d is None or d >= cur_d):
                latest[gate] = rec
    return latest


def lite_waivers(records):
    return [r for r in records if str(r["meta"].get("lane", "")).lower() == "lite"
            and str(r["meta"].get("status", "")).lower() in ("passed", "waived")]


def declared_phase(state_text):
    """Extract the declared SDLC phase — narrative declaration wins over the State Block."""
    block_match = re.search(re.escape(STATES_BEGIN) + r".*?" + re.escape(STATES_END) + r" -->",
                            state_text, re.DOTALL)
    outside, block_value = state_text, None
    if block_match:
        outside = state_text.replace(block_match.group(0), "", 1)
        m = re.search(r"\|\s*SDLC Phase\s*\|\s*([^|]+)\|", block_match.group(0))
        if m:
            block_value = m.group(1).strip().strip("*_ ")
    for pat in (r"\*\*SDLC Phase:?\*\*\s*(.+)",
                r"\*\*Phase:?\*\*\s*(.+)",
                r"\|\s*SDLC Phase\s*\|\s*([^|]+)\|"):
        m = re.search(pat, outside, re.MULTILINE)
        if m:
            return m.group(1).strip().strip("*_ ")
    return block_value


def phase_vocabulary_ok(value):
    if value is None:
        return True  # absence is a warning, not vocabulary drift
    return any(p.lower() in value.lower() for p in CANONICAL_PHASES)


def has_source_tree(project):
    for d in SOURCE_DIRS:
        dirpath = project / d
        if dirpath.is_dir():
            for f in dirpath.rglob("*"):
                if f.is_file() and f.name.lower() not in NONTRIVIAL_EXCLUDE:
                    return True
    for f in project.iterdir():
        if f.is_file() and f.suffix.lower() in GIT_EXTENSIONS:
            return True
    return False


def evidence_links_missing(body, project):
    """Markdown links and backticked paths in a record body that don't resolve."""
    missing = []
    for target in re.findall(r"\]\(([^)]+)\)", body):
        target = target.split("#")[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (project / target).exists():
            missing.append(target)
    for target in re.findall(r"`([^`]+\.[A-Za-z0-9]{1,5})`", body):
        if target.startswith(("http", "forge-gate")) or ("/" not in target and "\\" not in target):
            continue  # URLs and bare file names are not resolvable evidence paths
        if not (project / target).exists() and not (project / target.split("#")[0]).exists():
            missing.append(target)
    return sorted(set(missing))


def record_completeness(rec):
    """Return list of defect strings for one gate record."""
    defects, meta, body = [], rec["meta"], rec["body"]
    gate = str(meta.get("gate", ""))
    if not gate:
        defects.append(f"{rec['file'].name}: front matter missing 'gate'")
    elif gate.strip().capitalize() not in CANONICAL_PHASES:
        defects.append(f"{rec['file'].name}: gate '{gate}' not a canonical phase")
    if is_placeholder(str(meta.get("date", ""))):
        defects.append(f"{rec['file'].name}: front matter missing/placeholder 'date'")
    if not str(meta.get("status", "")).strip():
        defects.append(f"{rec['file'].name}: front matter missing 'status'")
    if not re.search(r"Product Owner Approval", body, re.IGNORECASE):
        defects.append(f"{rec['file'].name}: no 'Product Owner Approval' section")
    else:
        m = re.search(r"Approved by\s*\|?\s*([^|\n]+)", body, re.IGNORECASE)
        if not m or is_placeholder(m.group(1).strip()):
            defects.append(f"{rec['file'].name}: Product Owner approval line not completed")
    rows = re.findall(r"^\|\s*\d+\s*\|", body, re.MULTILINE)
    if not rows:
        defects.append(f"{rec['file'].name}: no criteria table rows")
    return defects


def files_changed_since(project, since_date):
    """Unique file names touched by git commits since a date (best effort)."""
    try:
        out = subprocess.run(
            ["git", "-C", str(project), "log", f"--since={since_date.isoformat()}",
             "--name-only", "--pretty=format:"],
            capture_output=True, text=True, timeout=30, check=True)
        files = {line.strip() for line in out.stdout.splitlines() if line.strip()}
        return files
    except (subprocess.SubprocessError, OSError):
        return None


# --------------------------------------------------------------------------
# State Block
# --------------------------------------------------------------------------

def build_state_block(phase, passed, missing, lite_count, exemption, violations):
    def fmt(rec):
        d = parse_date(str(rec["meta"].get("date", "")))
        return f"{rec['meta'].get('gate')} ({d.isoformat() if d else 'date?'})"
    passed_s = ", ".join(fmt(r) for r in (passed.get(p) for p in CANONICAL_PHASES if p in passed)) or "none"
    missing_s = ", ".join(missing) if missing else "none"
    compliance = ("compliant" if not violations
                  else f"{len(violations)} violation(s) — run forge-gate.py for details")
    return (
        f"{STATES_BEGIN} (generated by forge-gate.py --refresh — do not hand-edit) -->\n"
        "| Field | Value |\n|-------|-------|\n"
        f"| SDLC Phase | {phase} |\n"
        f"| Gates passed | {passed_s} |\n"
        f"| Gates missing | {missing_s} |\n"
        f"| Lite Lane waivers | {lite_count} |\n"
        f"| Legacy exemption | {'active (' + str(exemption['meta'].get('declared', 'date?')) + ', pre gate-framework work)' if exemption else 'none'} |\n"
        f"| Compliance | {compliance} |\n"
        f"{STATES_END} -->"
    )


def refresh_state_block(project, block):
    """Insert/replace the State Block between the forge-gate markers."""
    path = project / "work" / "PROJECT-STATE.md"
    text = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
    if not text:
        text = "# Project State\n\n"
    pattern = re.compile(re.escape(STATES_BEGIN) + r".*?" + re.escape(STATES_END) + r" -->",
                         re.DOTALL)
    if pattern.search(text):
        text = pattern.sub(block, text, count=1)
    else:
        lines = text.splitlines()
        insert_at = 0
        for i, line in enumerate(lines):
            if line.startswith("---") and i == 0:
                for j in range(1, len(lines)):
                    if lines[j].strip() == "---":
                        insert_at = j + 1
                        break
                break
            if line.lstrip().startswith("#"):
                insert_at = i + 1
                break
        text = "\n".join(lines[:insert_at] + [""] + [block] + [""] + lines[insert_at:])
    path.write_text(text, encoding="utf-8")
    return path


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def check_project(project, max_lite_files):
    res = Result()
    state_path = project / "work" / "PROJECT-STATE.md"

    if not (project / ".git").exists() and not (project / "docs" / "PROJECT-DEFINITION.md").exists():
        res.warnings.append("no .git and no docs/PROJECT-DEFINITION.md — is this a bound ForgeOS project?")

    # 1. PROJECT-STATE exists
    if not state_path.exists():
        res.violations.append("work/PROJECT-STATE.md missing — project state is not recorded")
        res.state = {"error": "PROJECT-STATE missing"}
        return res
    state_text = state_path.read_text(encoding="utf-8", errors="replace")

    # 2. canonical vocabulary
    phase_value = declared_phase(state_text)
    if not phase_vocabulary_ok(phase_value):
        res.violations.append(
            f"PROJECT-STATE declares phase '{phase_value}' — not canonical SDLC vocabulary "
            f"({'/'.join(CANONICAL_PHASES)}); project has drifted from the Framework")
    elif phase_value is None:
        res.warnings.append("PROJECT-STATE declares no recognisable SDLC phase")

    # 3-6. gate records
    records, exemption = load_gate_records(project)
    if not records and not exemption:
        res.violations.append("no gate records in work/gates/ — no phase transition is evidenced")
    incomplete = [d for rec in records for d in record_completeness(rec)]
    res.violations.extend(incomplete)

    bad_evidence = []
    for rec in records:
        if str(rec["meta"].get("status", "")).lower() != "passed":
            continue
        for target in evidence_links_missing(rec["body"], project):
            bad_evidence.append(f"{rec['file'].name}: evidence not found: {target}")
    res.violations.extend(bad_evidence)

    passed = passed_gates(records)
    missing = [p for p in CANONICAL_PHASES if p not in passed]
    lites = lite_waivers(records)

    # 5. src without Develop gate
    if has_source_tree(project) and "Develop" not in passed:
        if exemption:
            res.warnings.append(
                "source exists without a Develop gate — covered by legacy exemption "
                f"({exemption['file'].name}, declared {exemption['meta'].get('declared', '?')})")
        elif lites:
            res.warnings.append("source exists without a Develop gate — covered by active Lite Lane waiver(s)")
        else:
            res.violations.append(
                "source tree exists but no Develop gate record passed — implementation is unevidenced "
                "(declare a legacy exemption or record the gate)")

    # marginal: lite waiver + git shows > threshold files changed since last gate date
    if lites:
        dates = [parse_date(str(r["meta"].get("date", ""))) for r in records]
        dates = [d for d in dates if d]
        if dates:
            since = max(dates)
            changed = files_changed_since(project, since)
            if changed is None:
                res.warnings.append("could not run git — Lite Lane file-count check skipped")
            elif len(changed) > max_lite_files:
                res.marginals.append(
                    f"Lite Lane active but {len(changed)} files changed since {since.isoformat()} "
                    f"(threshold {max_lite_files}) — MARGINAL: ask the Product Owner before proceeding")
        for rec in records:
            if str(rec["meta"].get("lane", "")).lower() != "lite":
                continue
            if re.search(r"\|\s*\d+\s*\|[^|]*\|\s*waived\s*\|", rec["body"], re.IGNORECASE):
                res.marginals.append(
                    f"{rec['file'].name}: Lite Lane record contains waived criteria — "
                    "MARGINAL: confirm with the Product Owner")

    # marginal: waived criteria inside standard-lane passed gates
    for rec in records:
        if str(rec["meta"].get("lane", "standard")).lower() == "standard" \
           and str(rec["meta"].get("status", "")).lower() == "passed" \
           and re.search(r"\|\s*\d+\s*\|[^|]*\|\s*waived\s*\|", rec["body"], re.IGNORECASE):
            res.marginals.append(
                f"{rec['file'].name}: passed standard gate contains waived criteria — "
                "MARGINAL: requires explicit Product Owner sign-off")

    # derive current phase for the State Block
    if passed:
        idx = max(CANONICAL_PHASES.index(p) for p in passed)
        current = CANONICAL_PHASES[idx + 1] if idx + 1 < len(CANONICAL_PHASES) \
            else "Improve (iteration complete — loop back to Specify)"
    elif phase_value and phase_vocabulary_ok(phase_value):
        # narrative declares a canonical phase (e.g. a continuous-delivery project
        # under a legacy exemption with no retroactive gate records)
        current = phase_value
    else:
        current = "Specify (no gates recorded)"

    res.state = {
        "declared_phase_raw": phase_value,
        "current_phase": current,
        "gates_passed": {p: str(passed[p]["meta"].get("date", "")) for p in CANONICAL_PHASES if p in passed},
        "gates_missing": missing,
        "lite_waivers": len(lites),
        "legacy_exemption": bool(exemption),
    }

    block = build_state_block(current, passed, missing, len(lites), exemption, res.violations)
    res.state["state_block"] = block
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description="ForgeOS gate/phase compliance verifier (WI-012)")
    ap.add_argument("--project", default=".", help="path to the ForgeOS-bound project")
    ap.add_argument("--refresh", action="store_true", help="regenerate the PROJECT-STATE State Block")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--quiet", action="store_true", help="suppress human-readable report")
    ap.add_argument("--max-lite-files", type=int, default=LITE_FILE_THRESHOLD,
                    help=f"Lite Lane file threshold (default {LITE_FILE_THRESHOLD}, WI-013)")
    args = ap.parse_args(argv)

    project = Path(args.project).expanduser().resolve()
    if not project.is_dir():
        print(f"error: project path not found: {project}", file=sys.stderr)
        return 3

    res = check_project(project, args.max_lite_files)

    if args.refresh:
        written = refresh_state_block(project, res.state.get("state_block", ""))
        if not args.quiet:
            print(f"State Block written: {written}")

    if args.json:
        print(json.dumps({
            "project": str(project),
            "exit_code": res.exit_code,
            "violations": res.violations,
            "marginals": res.marginals,
            "warnings": res.warnings,
            "state": {k: v for k, v in res.state.items() if k != "state_block"},
        }, indent=2))
        return res.exit_code

    if not args.quiet:
        print(f"forge-gate: {project}")
        s = res.state
        if "error" not in s:
            print(f"  current phase : {s.get('current_phase')}")
            print(f"  gates passed  : {s.get('gates_passed') or 'none'}")
            print(f"  gates missing : {', '.join(s.get('gates_missing', [])) or 'none'}")
            print(f"  lite waivers  : {s.get('lite_waivers')}   legacy exemption: "
                  f"{'active' if s.get('legacy_exemption') else 'none'}")
        for v in res.violations:
            print(f"  VIOLATION: {v}")
        for m in res.marginals:
            print(f"  MARGINAL : {m}")
        for w in res.warnings:
            print(f"  note     : {w}")
        if res.violations:
            print(f"result: FAIL ({len(res.violations)} violation(s)) — the SDLC was NOT followed as recorded")
        elif res.marginals:
            print("result: MARGINAL — Product Owner decision required before proceeding")
        else:
            print("result: COMPLIANT — declared state is backed by gate records")

    return res.exit_code


if __name__ == "__main__":
    sys.exit(main())
