# Work Item — Hermes Program Manager Hooks (WI-014)

## Identification

| Field | Value |
| ----- | ----- |
| Work Item ID | WI-014 |
| Title | Wire ForgeOS Program Manager protocol into the Hermes `forgeos` skill: session-start gate check, approval-gated record writes, kanban mirror |
| Work Item Type | Enhancement (platform integration — Hermes) |
| Status | **Approved / In SDLC** — PO chat approval 2026-12-05 |

## Origin

| Field | Value |
| ----- | ----- |
| Source Platform | Manual (PO decision 2: Hermes is the primary AI Program Manager platform) |
| Reported By | AI Program Manager (Hermes) |
| Date Imported | 2026-12-05 |

## Description

```text
What needs to be done:
Update the Hermes forgeos skill (software-development/forgeos) so every
ForgeOS-governed session:
  1. SESSION START: runs forge-gate.py --project <path> and presents the
     State Block result ("where we are") BEFORE any engineering work;
     exit 2 (marginal) => ask the Product Owner; exit 1 => surface
     violations first.
  2. GATE WRITES: a work/gates/ record is created/updated ONLY after an
     explicit Product Owner approval message (chat of record); never
     self-approved by the AI.
  3. VERIFY INDEPENDENCE: Verify-phase work is executed in a FRESH
     Hermes session with no implementation context (framework rule,
     WI-011 item 4; mechanically natural in Hermes).
  4. STATE CAPTURE (PO question, 2026-12-05): work/PROJECT-STATE.md
     (State Block via --refresh) is the single source of truth for
     "where are we"; Hermes Kanban is an OPTIONAL live mirror (one card
     per active Work Item, lanes = SDLC phases) — a cockpit view, never
     the record. Repos travel; kanban state does not.

Why it is required:
Enforcement must live where the owner works. Hermes is that place.

Value delivered:
Compliance checked at every session start; owner never surprised.
```

## Validation

* Sufficient description: **Yes** · Clear business objective: **Yes** · Engineering relevance: **Yes**
* Conflicts identified: None — platform adaptation only; the Framework owns all engineering semantics (runtime-configuration policy respected)
* Duplicate of: None · Validation outcome: **Accepted**

## Engineering Impact

| Field | Value |
| ----- | ----- |
| Technical Risk | Low · Implementation Complexity | Low |
| Security Impact | None |
| Affected Components | Hermes profile skill `software-development/forgeos` (not part of the ForgeOS repo) |

## Related

* WI-011, WI-012, WI-013 · `.clinerules` runtime-configuration policy in `AGENTS.md`
