---
purpose: Record the formal Quality Gate review that verifies an SDLC phase's Exit Criteria before work proceeds to the next phase.
when_used: At every phase transition, before work enters the next SDLC phase. One record per gate review, stored at `work/gates/`.
produced_by: Forge-Session-Management (record authored at gate review), Collaboration Orchestration (criteria selection)
consumed_by:
  - Product Owner (approval)
  - forge-gate.py (compliance verification, State Block generation)
  - Forge-Context-Loading (session start)
category: 04-Quality
template_type: primary
framework_authority: Framework/01-Workflow/README.md (Quality Gate Records)
---

# Quality Gate Record

A phase is complete only when its Exit Criteria are met and its **Quality Gate** has passed. This record is the evidence. It is created **per gate review** (per Product Owner decision 2026-12-05) and is the artefact `forge-gate.py` verifies.

## File Naming and Location

```text
work/gates/<NN>-<phase>--<slug>.md
```

* `NN` — zero-padded sequence (01, 02, …) keeping records ordered.
* `<phase>` — Specify | Design | Develop | Verify | Release | Operate | Improve.
* The **latest passed record per phase** is authoritative for compliance checking.

## Front Matter (machine-read — keep fields exact)

```yaml
---
gate: Verify                      # one of the seven canonical phases
work_items: [WI-000]              # Work Item(s) this gate review covers
date: 2026-12-05                  # ISO-8601 date the gate was reviewed
status: passed                    # passed | failed | waived
lane: standard                    # standard | lite   (lite = WI-013 Lite Lane)
verifier_session: fresh-session: <describe>   # see Independence Rule below
---
```

## Template Body

```markdown
# Quality Gate — <Phase>

## Criteria (from Framework/01-Workflow/<NN>-<Phase>/README.md)

| # | Criterion | Result | Evidence |
|---|-----------|--------|----------|
| 1 | <criterion as written in the phase README> | pass | <file path / command + output location> |
| 2 | <criterion> | pass | <evidence> |

## Waivers

(none — or one line per waived criterion, each with a Product Owner approval
reference; waived criteria make the gate **marginal** and require PO sign-off)

## Product Owner Approval

| Field | Value |
|-------|-------|
| Approved by | <Product Owner> |
| Approval date | <ISO-8601 date> |
| Approval record | <chat of record / Work Item reference> |

## Residual Risks

(none — or list)
```

## Rules

1. **No record, no transition.** Work proceeds to the next phase only when this record exists, `status: passed`, and the Product Owner approval line is completed.
2. **Evidence, not assertion.** Every criterion row cites a file path or a command with its output location. `forge-gate.py` resolves evidence paths and fails the project when they do not exist.
3. **Independence Rule (mandatory).** The **Verify** gate must be reviewed in a **fresh session** — a new AI session containing no implementation context from the Develop work (Product Owner decision 2026-12-05). Record the fresh session in `verifier_session` (e.g. `fresh-session: Hermes session opened 2026-12-06, saw only test evidence`). A verifier session that also implemented the work cannot pass this gate.
4. **Approval, never self-service.** The AI proposes; the Product Owner approves. The approval line is completed only by, or with the explicit recorded instruction of, the Product Owner.
5. **Lite Lane records** use `lane: lite` and carry a one-line justification; they cover Verify + Release only (see `Framework/01-Workflow/README.md` → Lite Lane).

## Related

* `Framework/01-Workflow/README.md` — Quality Gate Records mandate, Lite Lane
* `Framework/07-Templates/09-Project Template/work/PROJECT-STATE.md` — State Block generated from these records
* `Framework/03-Governance/change-management.md` — exceptions authority
