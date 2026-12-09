# Manual Power BI build guide

This guide describes the intended final report **after** the missing inputs are verified. Coordinates are design targets on a 1920 × 1080 canvas; no Desktop layout has been rendered or tested. Until then, retain the generated status pages and never substitute synthetic examples as NBA findings. The [project README](PROJECT_README.md) explains the limited ARC-only prototype and source attribution.

## Shared layout

Use Segoe UI, a charcoal/navy canvas `#111827`, light text `#F5F7FA`, teal `#59D6C9` and amber `#F0B85A`, plus labels rather than color alone. Apply `theme.json` and test contrast in Desktop. Every page: header `(64,40,1792,80)`, methods link `(1664,64,192,48)`, body starting y=160, source/snapshot/sample footer `(64,992,1792,48)`. Use a page navigator, a methods button and a reset-filters bookmark. Set useful alt text as a question on every visual, titles, keyboard tab order, units and interactions; test each manually. Any proposed model object below that is absent is a future dependency, not a real result.

## Executive Summary

Once salary and payroll data are cleared, add four KPI cards at `(64,160,400,112)`, `(480,160,400,112)`, `(896,160,400,112)`, `(1312,160,544,112)` for player coverage, team coverage, season and verified headline. Add a salary-share vs impact scatter `(64,304,1040,576)` with one player-season per point, explicit units, source, season and eligibility; add reference lines only after their meaning is defined. Add a ranked value-gap panel `(1136,304,720,576)` showing five highest and five lowest verified gaps with labels. A blank/blocked status replaces each missing metric. Single-season slicers filter connected facts only.

## Player Value Explorer

The generated ARC-only table is at `(64,496,1792,448)` and its three dropdown slicers are at `(64,400,320,80)`, `(400,400,320,80)` and `(736,400,320,80)`. These are unrendered file definitions. With verified salary data, place season and contract slicers in that band, a player salary-share vs impact scatter `(64,496,1040,448)`, and a sortable ranked table with data bars `(1136,496,720,448)`. Add a Player Profile drill-through page and a tooltip page containing player, season, metric, salary, expected share, gap, minutes and source; use explicit labels and tested filter context. Without a time-safe model, show ARC only.

## Fatigue Lab

After validating game locations and inputs, use two separate forest plots or tables for margin points and win odds ratios, each with estimate, 95% interval and sample size: `(64,192,864,584)` and `(960,192,896,584)`. Place rest-day and travel bands `(64,800,864,144)` and `(960,800,896,144)` as descriptive summaries. Label the comparison and confounders; do not imply causation or that slicers refit precomputed coefficients. If native error bars cannot be configured, show estimate, lower and upper columns in a table.

## Team Efficiency

After complete comparable payroll snapshots are obtained, add payroll share vs win percentage scatter `(64,192,1040,688)` and labeled team ranking `(1136,192,720,688)`; show the season, denominator and incomplete-payroll exclusions. Keep axes untruncated and explain that spending and winning are associated, not necessarily causal.

## GM Trade Target Board

With a specified team situation, as-of date, validated contract status and eligibility, add budget parameter and criteria `(64,192,600,176)`, five-row candidate table `(64,400,1792,440)` and logic/limitations text `(64,864,1792,80)`. The slider filters candidate salary share only; separate review is needed for cap matching, assets, health and player willingness. Show fewer than five when fewer qualify.

## Backtest

Once a leakage-safe real dataset exists, add predicted vs realized decile chart `(64,192,1008,576)`, hit rate vs naive baseline with denominators `(1104,192,752,272)`, and failures/attrition `(1104,496,752,272)`. Display model version, training cutoff, outcome counts, missingness, contract persistence and overlapping comparator limitations. Weak or negative findings must remain visible.

## Methods & Limits

Use source and license text `(64,192,864,304)`, definitions and chronology `(960,192,896,304)`, limitations and update instructions `(64,528,1792,352)`. Include the source, snapshot, modifications, qualification and coverage limits, and what checks are still required. Make this page reachable from all other pages.

## Final verification

Compare every headline against the raw input and exported table; test season, team and contract slicers on every connected visual; inspect drill-through, tooltips, navigation, reset and tab order; check color contrast, text clipping, screen-reader alt text, and small sample warnings. Use Power BI's Performance Analyzer on a representative interaction. Record actual results in `docs/dashboard_review.md`. Never state that a visual renders or a model works until tested in Desktop.
