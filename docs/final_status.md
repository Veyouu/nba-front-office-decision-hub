# Project status and handoff — 9 December 2026

**Outcome:** A source-backed ARC descriptive portfolio prototype and generated Power BI project are available. The original front-office decision system is **not complete**: crucial salary, game, rights and time-aware data are unavailable or unverified. The blocked pages explicitly say so; synthetic outputs are tests only.

## Delivered and checked

- Real LUMA ARC v2 extract: 3,179 player-season rows, 864 players, eight seasons and 2,991 publisher-qualified rows, with source attribution. Independent scripts reconcile the tables and the retrospective report to the frozen source.
- A saved [Power BI web player explorer](https://app.powerbi.com/groups/1857ab45-3a5c-4a0a-b575-38062cdef7cf/reports/5b039219-04e3-4fb6-8397-9a4f170e5a5b/205b98d9dff950a75e47?experience=power-bi) in My workspace, with a visible data table and source/limitations text. Its default visual layout is small and needs manual refinement.
- A generated [PBIP prototype](../dashboard/NBA_Front_Office_Hub.pbip), draft ARC-only TMDL model, seven status pages, a standalone theme and a [manual build guide](../dashboard/manual_build_guide.md). The report definitions passed Microsoft's CLI schema validation with zero errors or warnings. The theme passed the official report-theme JSON schema; the semantic-model properties JSON passed its schema. These are file checks, not Desktop or model validation.
- The existing SQL scripts executed in a temporary MySQL 8.4 server with synthetic fixture checks; a separate ARC-only star schema loaded and reconciled every real row. The broader salary/game schema has not been loaded with real source data.
- An updated [decision memo](../reports/decision_memo.md), [walkthrough](../reports/walkthrough_90_seconds.md) and [12 interview answers](../reports/interview_questions.md) distinguish real descriptive results from unresolved work.
- On this date, 25 Python tests passed. Source reconciliation and the report headline check passed. All 46 generated or related report JSON files parsed successfully. Report and model rendering, DAX and M execution were not tested in Desktop.

## Blocked requirements

1. A freely usable, complete, comparable salary and contract dataset covering all eight seasons, including 2024–25 and 2025–26. Workbook rights, salary basis and completeness are unresolved. No free source meeting all requirements has been confirmed.
2. Approved player/contract crosswalks and traded-player allocation; existing researched identities are review candidates only.
3. Rights-cleared eight-season game data, actual venue identities, neutral-site definitions, arena coordinates, elevation and time-zone history. Known source-venue contradictions remain.
4. A performance metric with verified information availability at the historical decision date; retrospective ARC v2 cannot be assumed leakage-free.
5. Actual salary-value rankings, contract-type analysis, fatigue effects, payroll efficiency, scenario-specific trade targets and an out-of-sample NBA backtest. No results for these have been fabricated.
6. Native Desktop verification and the full requested visuals, measures, interactions, navigation, accessibility and performance review. The PBIP is a prototype; its pages are not the full requested dashboard. The user must set the `DataFolderPath` and test refresh in Desktop as described in [project setup](../dashboard/PROJECT_README.md).

No purchase or subscription was made. Raw restricted or rights-uncertain source files remain excluded from Git; permission to model or publish cannot be inferred from a free download. The prior Stats Perform inquiry sought information only and did not authorize a purchase.
