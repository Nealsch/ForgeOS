# 04-Quality

Skills in this category establish, verify, and protect software quality throughout the SDLC. Together they cover the quality discipline from strategy and planning, through execution and evidence, to the release readiness gate.

**Quality Assurance and Quality Control are not separate skills in ForgeOS.** They are the two halves of this category working together: assurance is the preventive, planned side (strategy, planning, performance objectives), and control is the detective, evidence-producing side (test execution, defect management, regression protection). The category as a whole provides both.

## Skills

| Skill | Responsibility |
| ----- | -------------- |
| [Forge-Test-Strategy](Forge-Test-Strategy/SKILL.md) | Defines how quality will be verified across the SDLC — approach, objectives, levels, and risk priorities. |
| [Forge-Test-Planning](Forge-Test-Planning/SKILL.md) | Turns the strategy into concrete test plans with scope, schedules, and entry/exit criteria. |
| [Forge-Automated-Test-Authoring](Forge-Automated-Test-Authoring/SKILL.md) | Authors automated tests (unit, integration, contract) from plans — test design, hermeticity, meaningful values, and mutation-scored quality feedback. |
| [Forge-Test-Execution](Forge-Test-Execution/SKILL.md) | Executes planned tests, captures evidence, and reports results and quality status. |
| [Forge-Regression-Testing](Forge-Regression-Testing/SKILL.md) | Verifies that existing behaviour keeps working as the system changes. |
| [Forge-Defect-Management](Forge-Defect-Management/SKILL.md) | Records, triages, tracks, and verifies defects from discovery to verified closure. |
| [Forge-Performance-Engineering](Forge-Performance-Engineering/SKILL.md) | Establishes, tests, and improves performance against explicit objectives. |
| [Forge-Technical-Debt-Assessment](Forge-Technical-Debt-Assessment/SKILL.md) | Identifies and assesses accumulated technical debt and its quality impact. |
| [Forge-Code-Audit](Forge-Code-Audit/SKILL.md) | Independently audits an existing codebase and produces an evidence-based findings register plus a standalone implementation brief for a separate coding agent — read-only, never implements. |
| [Forge-Release-Readiness-Assessment](Forge-Release-Readiness-Assessment/SKILL.md) | Consolidates quality evidence into an evidence-based verdict for the Verify-to-Release gate. |

## Relationship To The SDLC

Quality skills are primary for the **Verify** phase, and contribute to **Design** (strategy), **Develop** (test authoring, performance engineering, regression protection), the **Verify-to-Release gate** (release readiness assessment), and **Improve** (whole-codebase audits and delta re-audits via Forge-Code-Audit).
