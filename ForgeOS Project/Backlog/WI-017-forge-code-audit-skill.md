# Work Item — Forge-Code-Audit Skill (WI-017)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-017 |
| Title | Add Forge-Code-Audit capability skill — independent codebase audit producing a remediation brief for a separate implementation agent |
| Work Item Type | Feature (new capability) |
| Status | **Approved / In SDLC** — PO chat approval 2026-12-11 (Hermes desktop session) |

## Origin

| Field | Value |
| ----- | ----- |
| Source Platform | Manual (Product Owner brings an authored auditor skill 2026-12-11) |
| Reported By | Product Owner, via AI Program Manager (Hermes) |
| Date Imported | 2026-12-11 |

## Description

```text
What needs to be done:
The owner authored a PowerShell code-auditor skill (source working copy
at work/powershell-code-auditor/SKILL.md, untracked). Its core is a
technology-independent capability no existing Skill covers: an
independent, read-only audit of an EXISTING codebase producing
  - an evidence-based audit report,
  - a findings register (severity + confidence, stable IDs),
  - a standalone implementation brief for a SEPARATE coding agent,
  - audit metadata supporting follow-up delta audits.
This is distinct from Forge-Code-Review (reviews change-sets before
integration) and Forge-Security-Review (security depth only). The
auditor/implementer separation (e.g. a stronger model audits, a faster
model implements) is part of the capability contract.

PO decisions 2026-12-11 (chat of record: Hermes desktop session):
  - Placement: Framework/05-Skills/04-Quality/Forge-Code-Audit/ —
    capability-level SKILL.md (technology-independent) with the full
    PowerShell method preserved verbatim as a non-normative technology
    annex file in the same folder (PowerShell-audit-method.md).
  - Full recorded path: this WI, a feature branch, and a PR (main is
    PR-protected); the PR is left open for PO review before merge.
  - The forge-gate VIOLATION on ForgeOS-the-repo itself (no work/gates/
    records; gate history lives in Work Item gate tables) was surfaced
    and PO-directed to a separate future WI — not resolved here.
  - After placement, a working copy of the PowerShell skill will be
    installed in the owner's Hermes profile skills (outside this repo).

Why it is required:
Closes a real capability gap (whole-codebase independent audit with a
hand-off brief to a different implementation agent); strengthens Verify
evidence and Improve-phase re-audits; formalises the owner's two-model
auditor/coder workflow inside framework governance.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: Technology-independence rule tension (Skills must be capability-focused; the source skill is PowerShell-specific) — resolved by PO decision: capability-level Skill plus non-normative technology annex, per the WI-007 precedent that language-specific rule sets stay out of the capability layer
* Duplicate of: None (all skill-catalogue gaps closed per the skill-gaps backlog; Forge-Code-Review covers change-set review, not whole-codebase audit) · Validation outcome: **Accepted**

## Classification (change-management)

| Field | Value |
| ----- | ----- |
| Change Type | Feature |
| Compatibility Impact | Additive (new Skill; no change to existing Skills, Workflow or Standards) |
| Version Effect | Minor bump at the next framework release |
| Approval Authority | Lead engineer + Product Owner — **PO approval recorded 2026-12-11 in chat** |

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low · Implementation Complexity | Low |
| Affected Components | `Framework/05-Skills/04-Quality/Forge-Code-Audit/SKILL.md` (new), `Framework/05-Skills/04-Quality/Forge-Code-Audit/PowerShell-audit-method.md` (new annex), `Framework/05-Skills/04-Quality/README.md` (skills table + SDLC paragraph), `Framework/01-Workflow/04-Verify/README.md` (Primary Skills list) |

## Verification Plan

* Metadata block parses as JSON; `skill`/`category` match the title and folder.
* Section skeleton matches the Forge-Code-Review exemplar; relative links resolve to existing files.
* Annex is byte-identical to the source skill except one inserted annex-status paragraph.
* forge-gate structural check re-run after the change (no regression).

## Related

* WI-007 (precedent: technology-specific rule sets stay out of the capability layer)
* WI-004 (04-Quality category population)
* Forge-Code-Review (complementary capability — change-set review)
* Source material: `work/powershell-code-auditor/SKILL.md` (untracked working file)
