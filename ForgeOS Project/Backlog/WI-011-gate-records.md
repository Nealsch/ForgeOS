# Work Item — Quality Gate Record Template + Canonical Home (WI-011)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-011 |
| Title | Mandate Quality Gate records: template, `work/gates/` home, PROJECT-STATE State Block, fresh-session Verify rule |
| Work Item Type | Feature (framework governance) |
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
Gates are prose-only today. Make them evidentiary:
1. Author Framework/07-Templates/04-Quality/Quality-Gate-Record-template.md
   (gate, work items, date, verifier session, criteria->evidence table,
   waivers, Product Owner approval line, residual risks; YAML front matter
   gate/date/status/work_items).
2. Add work/gates/ to the Project Template scaffold (per-gate record files
   per PO decision 2026-12-05).
3. Mandate in 01-Workflow/README.md: no phase transition without a gate
   record in work/gates/.
4. Amend 04-Verify/README.md: verification MUST run in a fresh session
   (PO decision 5, mandatory).
5. Define the PROJECT-STATE State Block: a script-generated header block
   (forge-gate.py --refresh) that makes current project state human-readable
   and evidence-derived, not self-attested.
6. Update canonical-project-structure.md matrix (work/gates/ mandatory,
   State Block mandatory for bound projects).

Why it is required:
Review finding 2026-12-05: enforcement is advisory only; gates have no
artifact, record format, or home; projects drift silently.

Value delivered:
"The SDLC was followed" becomes a file-backed, auditable answer.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: Yes — touches 5 framework docs; resolved via edits listed above (additive, no contradiction of authority hierarchy)
* Duplicate of: None · Validation outcome: **Accepted**

## PO Decisions (2026-12-05, chat)

1. Gate record home: **per-gate files** in `work/gates/` (not a single ledger).
2. Verifier script: **Python**, OS-agnostic (WI-012).
5. Fresh-session verification: **mandatory**, recorded in the gate record (`verifier_session`).

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low (additive docs/templates; one behavioural rule) |
| Implementation Complexity | Medium |
| Security Impact | None |
| Affected Components | 07-Templates (new template, Project Template scaffold), 01-Workflow/README.md, 01-Workflow/04-Verify/README.md, 09-Onboarding/canonical-project-structure.md |

## ForgeOS Routing Recommendations

| Field | Value |
| ----- | ----- |
| Recommended Lead Agent | Technical Writer |
| Supporting Agents | QA Engineer (record semantics), Architect (consistency) |
| Required Skills | Forge-Documentation-Generation, Forge-Standards-Compliance |
| Required Templates | Quality-Gate-Record-template (authored by this WI) |
| Recommended Initial SDLC Phase | Develop (Specify decisions made by PO 2026-12-05) |

## Related

* WI-012 (forge-gate.py consumes these records) · WI-013 (Lite Lane waives gates) · review findings 2026-12-05 (conversation of record)
