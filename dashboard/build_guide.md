> **2026-12-09 update:** A limited ARC-only web report and a schema-checked PBIP prototype now exist. See [project setup](PROJECT_README.md) and the [seven-page manual guide](manual_build_guide.md). The decision dashboard, model refresh and Desktop checks remain incomplete.

# Power BI build guide and verification plan

**No `.pbix` has been created or validated.** Do not start a real-data build until publisher terms, coverage, adapters, joins, model features and reporting-table contracts are cleared. The SQL schema currently lacks several reporting tables described in [model_design.md](model_design.md); create and validate them upstream first. A Mac user may need access to a supported Power BI Desktop environment. This document does not assert installation or licensing availability.

1. **Prepare data.** From permitted sources, complete season-level source and rights documentation, clean the data, reconcile keys and trades, create the proposed reporting tables and audit them against source aggregates. Ensure player/salary gap predictions are out-of-time; use one selected model version. Derive a verified scenario-specific candidate table only after current roster and criteria are confirmed. Do not export or publicly upload restricted source material without the required rights.
2. **Open Desktop and import.** Create a new report. Use Get Data to import the validated MySQL reporting views or approved local extracts. Keep numeric shares as decimal fractions, dates as dates, keys as integers/text consistently, and labels as text. The contracts in model_design.md are proposed; no actual view or extract is available yet.
3. **Build the model.** Create the dimension-to-fact relationships in model_design.md as one-to-many, single-direction. Leave fatigue effects and budget parameter disconnected. Verify uniqueness and referential integrity, cross-filter behavior and missing keys. Do not add an active opponent-to-team relationship or connect fact tables to each other. Mark the date table if using date-intelligence later.
4. **Add measures.** Create the DAX in [measures.md](measures.md), applying each indicated percentage, decimal or currency format. Perform a DAX syntax check in Desktop and compare sample output against independently calculated source rows. Do not create calculated columns for these measures.
5. **Add the budget slider.** Use Modeling > New parameter > Numeric range, name it `Budget Parameter`, choose decimal values 0 to 1 in 0.01 increments, and add its slicer. Confirm the table/column is named `Budget Parameter` / `Budget Share` (rename if needed) and remains disconnected. Set default to 0.20 and format as percent; the explicit `[Budget Limit]` measure is used instead of depending on a generated measure.
6. **Build the five pages.** Follow [layout_spec.md](layout_spec.md). For Player Value Explorer, use unique player label in scatter details, single-season slicer, and an explicit contract-type slicer. Create a player drill-through page and add a report-page tooltip with the listed fields; configure the scatter's tooltip to that page. Verify player and season context after drill-through.
7. **Build the board.** Add single-select scenario, season and contract-type slicers and the parameter slider. Put unique player label and candidate measures in a table. Set visual filter `[Board Top Five]` to 1. Verify eligibility, scenario date, no current-team players, salary threshold, rank order, deterministic ties, unknown types and behavior with fewer than five candidates. A missing or incomplete scenario must show a blocked/no-candidates state.
8. **Verify fatigue and backtest.** For fatigue, show only one effect key per row and separate outcome units; check confidence limits and counts against a vetted model export. Disable filters that falsely suggest refitting. For backtest, filter to a single model version and definition; verify pooled hit numerators/denominators, missing outcomes and period against source outputs. Repeat players and the overlapping comparator require clear caveats.
9. **Finish accessibility and publication checks.** Test keyboard navigation, alt text, readable contrast, tooltips, blanks, dates, and 16:9 layout. Refresh, reopen and inspect the file; record Power BI version, data version and validation results. Publishing or sharing derived or raw data requires appropriate source rights and user authorization where applicable. Never claim a `.pbix` is complete without building and checking it.

## Suggested verification matrix

| Check | Expected result | Current status |
|---|---|---|
| Eight completed seasons in each required input | Per-season counts reconcile to source | Blocked — real files not verified. |
| Source and public-use rights | Terms documented for intended modeling and publication | Blocked — unresolved. |
| Reporting table grains and joins | Unique keys; no lost or duplicated fact rows | Not run — tables do not exist. |
| DAX, relationships, filters and visual totals | Match independent calculations under tested contexts | Not run — the proposed decision model and visuals have not been built or tested. A separate single-table ARC model was opened and checked in Power BI web. |
| Trade board slider and ties | Only eligible, within-budget rows; at most five | Not run — no trade-board semantic model; the separate ARC-only web model does not contain trade-board data. |
| Model effects, intervals, sample counts, backtest | Match validated real model outputs | Blocked — no real outputs; fatigue dependence caveat unresolved. |
| `.pbix` refresh and visual accessibility | Opens, refreshes and matches design | Not run — no `.pbix` built. |

## Phase 5 verification log — 2026-12-07

- Passed: checked the four dashboard documents for existing local file links and balanced Markdown code fences.
- Passed: the existing Python test suite ran 14 tests. These validate synthetic cleaning, EDA and model prototypes; they do **not** validate DAX or Power BI.
- Passed: a basic credential-pattern search of the dashboard documents found no matches; this is not a comprehensive secret audit.
- Not tested: MySQL queries, reporting-table exports, DAX syntax, relationships, visuals, filters, slider behavior, refresh, accessibility and `.pbix` execution. A Power BI build was not created.
- Blocked: real findings, player cases, data coverage and intended public/modeling usage rights, validated salary/contract/arena sources and fatigue inference.
