# work/gates/ — Quality Gate Records

Per-gate record home for this project (WI-011, PO decision 2026-12-05: per-gate files, not a ledger).

* Format: `Framework/07-Templates/04-Quality/Quality-Gate-Record-template.md`
* Naming: `<NN>-<phase>--<slug>.md` — e.g. `01-specify--exam-roster.md`, `02-develop--wi-014.md`
* Rule: **no phase transition without a passed record here** (Product Owner approval line completed).
* The latest `status: passed` record per phase is authoritative for `forge-gate.py`.

## Legacy exemption

Work completed **before 2026-12-05** (before gate records existed) is exempted by Product Owner declaration — record it in `legacy-exemption.md` in this folder:

```yaml
---
type: legacy-exemption
declared: 2026-12-05
declared_by: Product Owner
scope: All work completed before 2026-12-05 (pre gate-framework)
---
```

The exemption covers only work predating the declared date. New work follows normal gate recording from the date of adoption. Exemptions burn down per `Framework/03-Governance/Standards-Applicability.md`.

## Lite Lane waivers

Small-change waivers (WI-013) live here as normal records with `lane: lite` front matter — e.g. `03-lite--docs-fix.md`. Verify + Release gates only.

> **Framework authority:** Framework/01-Workflow/README.md (Quality Gate Records, Lite Lane) · Framework/07-Templates/04-Quality/Quality-Gate-Record-template.md
