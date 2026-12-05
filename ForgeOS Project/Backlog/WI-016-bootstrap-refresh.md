# Work Item — Bootstrap Script Refresh (WI-016)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-016 |
| Title | Replace stale bootstrap scripts with OS-agnostic Python scaffolders matching the current tree |
| Work Item Type | Maintenance (tooling) |
| Status | **Approved / In SDLC** — PO chat approval 2026-12-05 |

## Origin

| Field | Value |
| ----- | ----- |
| Source Platform | Manual (review finding 2026-12-05) |
| Reported By | AI Program Manager (Hermes) |
| Date Imported | 2026-12-05 |

## Description

```text
What needs to be done:
D:\Code Library\forgeos-bootstrap.ps1 and
forgeos-project-template-bootstrap.ps1 predate the current tree:
  - reference Framework\03-Rules (now 03-Governance), root Version/ and
    Scripts/ (no longer exist);
  - miss 11-Collaboration Orchestration and 12-Glossary;
  - miss the new work/gates/ scaffold slot (WI-011);
  - Windows-only (PO is off-Windows-ready; WI-012 language decision).

Replace with Python (stdlib only, idempotent, dry-run flag):
  - forgeos_bootstrap.py          (framework repo scaffold)
  - forgeos_project_template_bootstrap.py (project scaffold from
    Framework/07-Templates/09-Project Template, including work/gates/)

Mark the .ps1 files DEPRECATED (header banner) pointing to the .py
replacements; do not delete without PO approval.

Why it is required:
Stale scaffolders would create wrong trees; Python matches the
OS-agnostic direction and the forge-gate tooling choice.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: None · Duplicate of: None · Validation outcome: **Accepted**

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low · Implementation Complexity | Low |
| Affected Components | `D:\Code Library\forgeos_bootstrap.py` (new), `forgeos_project_template_bootstrap.py` (new), both legacy `.ps1` files (deprecation banner) |

## Verification Plan

* Dry-run both scripts against a scratch dir; diff resulting tree against the canonical structure.

## Related

* WI-011 (work/gates/), WI-012 (Python tooling decision)
