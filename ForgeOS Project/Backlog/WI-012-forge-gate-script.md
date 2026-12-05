# Work Item — forge-gate.py Fail-Loud Verifier (WI-012)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-012 |
| Title | Author `ForgeOS Project/Scripts/forge-gate.py` — OS-agnostic gate/phase compliance verifier and State Block generator |
| Work Item Type | Feature (framework tooling) |
| Status | **Approved / In SDLC** — PO chat approval 2026-12-05 |

## Origin

| Field | Value |
| ----- | ----- |
| Source Platform | Manual (Framework effectiveness review, 2026-12-05) |
| Reported By | AI Program Manager (Hermes) on PO direction |
| Date Imported | 2026-12-05 |

## Description

```text
What needs to be done:
Author forge-gate.py (Python 3.8+, stdlib only, POSIX/Windows):
  forge-gate.py --project <path> [--refresh] [--json] [--quiet]

Checks (exit 1 on violation):
  1. work/PROJECT-STATE.md exists for a bound project.
  2. Declared phase uses canonical vocabulary (Specify..Improve); invented
     vocabularies ("Phase 3 - ...") are drift violations.
  3. Gates marked passed in PROJECT-STATE have matching records in
     work/gates/ with required fields (gate, date, status, PO approval,
     criteria+evidence rows).
  4. Evidence links inside gate records resolve to existing files.
  5. Non-trivial src/ exists without a passed Develop gate record -> fail,
     unless a legacy exemption (work/gates/legacy-exemption.md, type:
     legacy-exemption, PO-declared) or an active Lite Lane waiver applies.

Marginal (exit 2 — "ask the Product Owner", per PO decision 4,
"no surprises"):
  a. Lite Lane waiver active but files changed since the last gate record
     date exceed the Lite Lane threshold (>10, WI-013 defaults).
  b. Formal gate record contains waived criteria.

Actions:
  --refresh  regenerate the PROJECT-STATE State Block from work/gates/
             evidence (between forge-gate markers; narrative preserved).
  --json     machine-readable result for the Hermes session-start hook.

Why it is required:
Fail-loud enforcement (PO decision 1) in the PO-chosen language (decision 2:
Python, OS-agnostic — owner may move off Windows).

Value delivered:
Any project auditable in seconds; drift cannot persist silently.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: None · Duplicate of: None (extends — does not replace — `wi006-audit.ps1`, which remains the skill-catalogue auditor)
* Validation outcome: **Accepted**

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low (read-only verifier except --refresh block rewrite) |
| Implementation Complexity | Medium |
| Security Impact | Positive — makes skipped verification visible |
| Affected Components | `ForgeOS Project/Scripts/forge-gate.py` (new); consumed by WI-014 Hermes hook |

## Verification Plan

* Run against a synthetic compliant fixture → exit 0.
* Run against a fixture with skipped gate → exit 1 with named violation.
* Run against nb-fresh-start (has gate records) → expected pass.
* Run against InvigilateIQ (drifted) → expected fail/legacy detection.

## Related

* WI-011 (record format), WI-013 (Lite Lane thresholds + marginal rule), WI-014 (session-start hook)
