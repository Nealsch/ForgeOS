# Work Item — Drift Normalisation: InvigilateIQ + StuBuntu (WI-015)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-015 |
| Title | Normalise existing bound projects onto the canonical SDLC vocabulary and record legacy exemptions |
| Work Item Type | Technical Debt (adoption repair) |
| Status | **Approved / In SDLC** — PO chat approval 2026-12-05 |

## Origin

| Field | Value |
| ----- | ----- |
| Source Platform | Manual (adoption audit, 2026-12-05) |
| Reported By | AI Program Manager (Hermes) |
| Date Imported | 2026-12-05 |

## Description

```text
What needs to be done:
InvigilateIQ (bound ForgeOS v1.0.1):
  - PROJECT-STATE "Phase" uses an invented vocabulary ("Phase 3 - Input
    validation & import"). Normalise to canonical SDLC phase vocabulary
    with the original plan retained as the project's own iteration plan.
  - Remove the duplicated "Framework authority" footer.
  - Declare a legacy exemption per Standards-Applicability.md: all work
    predating 2026-12-05 is "pre gate-framework" (PO decision 3); record
    work/gates/legacy-exemption.md (PO-declared, scope- and time-bounded
    per change-management Exceptions: applies to work completed before
    2026-12-05). NEW work from adoption of WI-011/WI-012 onward follows
    gate records normally.

StuBuntu (bound ForgeOS v1.0.1):
  - Record truthful state: bound, initiated, DORMANT since 2026-09-19;
    legacy exemption covering pre-2026-12-05 work. No fabricated progress.

nb-fresh-start:
  - No repair needed (faithful adoption; already records gates).
  - Generate its State Block with forge-gate.py --refresh as the first
    real-world validation of WI-012.

Why it is required:
Review evidence 2026-12-05: drift was invisible. Normalisation makes the
existing projects honestly representable under the new enforcement model
without fabricating gate records for work already done.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: None — exemptions burn down per `Standards-Applicability.md`; new work is always in-scope
* Duplicate of: None · Validation outcome: **Accepted**

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low (documentation-only) |
| Affected Components | `InvigilateIQ/work/PROJECT-STATE.md`, `InvigilateIQ/work/gates/legacy-exemption.md` (new), `StuBuntu/work/PROJECT-STATE.md`, `StuBuntu/work/gates/legacy-exemption.md` (new) |

## Related

* WI-011, WI-012 · `Framework/03-Governance/Standards-Applicability.md` · `change-management.md` Exceptions
