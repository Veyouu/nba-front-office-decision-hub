# Power BI page layout specification

**Design status:** specification only; no dashboard has been built or verified. All real visuals are blocked until rights, coverage, data contracts and model validation are resolved. Use a clearly visible `BLOCKED — no verified real data` status panel in any preview. Never replace it with synthetic observations or an invented headline.

## Shared design and behavior

- Intended audience: GM or assistant GM; each page answers one decision question. Use consistent 16:9 pages, a white or near-white canvas, dark charcoal text, navy for neutral metrics, teal for favorable gaps and amber for caution. Do not rely on color alone; use labels and meaningful contrast. No 3D, decorative charts or unlabeled axes.
- Page header: title, short question, source/season/refresh status, and visible info icon or navigation to Methods & Limits. Keyboard-accessible slicers and meaningful visual alt text. Display sample sizes, missingness, units and model version where relevant.
- Season selection is single-select on player and team comparisons. A contract-type slicer retains an explicit unknown group. Team slicers only apply to team/game facts; they do not filter player-season totals. Clearly label season, data grain and as-of date.
- Separate direct data from model-derived estimates. Blank means unavailable, never zero. Show units directly on titles/axes, including percentage **of cap** and percentage **points of cap**. Suppress visuals when required filters, rights, coverage or inputs are missing.

## 1. Overview — where does spending align with results?

- Top row: one evidence-backed headline only after verification, with season, denominator and linked supporting chart. Until then display `Finding unavailable — data not validated`.
- Main visual: scatter with one team per point; x = `[Team Payroll Share]` (% of cap), y = `[Team Win Percentage]` (%), unique team label in details and tooltip. Require one season and comparable complete payroll. Annotate that association does not establish causation.
- Companion KPI cards: team count with complete payroll, player salary coverage, and sample season. A data-status card points to source and rights limitations. Do not present a wins-per-payroll ranking across different season lengths.
- Backtest strip or table: `[Selected Hit Rate]` vs `[Baseline Hit Rate]`, selected and baseline denominators, missing outcomes and `[Hit Rate Difference]` by season N. Show model version and the survival/persistence caveat; no false confidence on the difference.

## 2. Player Value Explorer — who has a positive or negative gap?

- Main scatter: one player-season per dot, single season required; x = `[Player Salary Share]` (% of cap), y = `[Player Performance]` (actual verified metric and units); size can be `[Player Minutes]` if useful. Color by explicitly labeled contract category. Report missing salaries and excluded minutes below the plot.
- Supporting table: unique player label, performance, minutes, salary share, expected share and value gap, sortable by gap. Use percentage-point wording when describing differences between shares. Do not combine unknown contract types with rookie, max or minimum.
- **Drill-through player page:** selected player and single season; cards for minutes, metric, salary and gap; definitions, provenance, contract category, eligibility and missingness. Historical trend by season only if each point is a correctly timed comparable model estimate; disclose model versions.
- **Tooltip page:** player label, season, metric name and value, minutes, salary share, expected share, gap, contract category and source/as-of date. For ambiguous context show `Not available`.

## 3. Fatigue Lab — what schedule stress is associated with outcomes?

- Two clearly separated tables or forest plots: one for margin effects in points and one for win odds ratios. Display estimate, 95% interval, complete team-game rows, game clusters, missing rows, sample label and version for each term. Do not put points and odds ratios on one axis; line at 0 for margin and 1 for odds ratio.
- If error-bar visual support is unavailable, use a table with estimate, low and high columns. A team/date slicer does not refit precomputed estimates; prevent it from changing this page or imply that it does. Surface league-wide sample and uncertainty limitations.
- Supporting descriptive cards: `[Team Game Rows]`, `[Distinct Games]`; if both teams appear, make the two-per-game relationship clear. First-game/missing travel exclusions and neutral-site handling must be disclosed. Association is not causation.

## 4. GM Trade Target Board — which players fit this defined situation?

- Required single-select controls: documented scenario and as-of date, season, contract type. Budget slider sets maximum individual salary as a fraction of cap. Display the scenario's role, age/minutes criteria, availability and source checks alongside the budget.
- Board table: player, `[Candidate Salary Share]`, `[Candidate Gap]`, position/role and eligibility note. Apply `[Board Top Five] = 1`; unique player key breaks ties. Show `Fewer than five players qualify` where appropriate and `No verified candidates` when no eligible data exists. Provide player drill-through with evidence and caveats.
- Include a visible review note: salary matching, apron rules, assets, medical information, willingness and roster fit require independent checks. The slider is a screen, not trade legality or a full cap projection.

## 5. Methods & Limits — what should a decision-maker trust?

- Explain the salary gap, chosen performance metric, season-end decision timing, training/test split, contract-group comparison and minutes threshold in everyday language.
- Explain fatigue confounders, uncertainty and missing team-dependence correction; travel is estimated distance rather than a documented flight. Describe backtest hit definition, naive comparison, overlapping groups, sample attrition and contract persistence.
- Link original publishers and terms, recording access date, license status, season coverage, restrictions and data refresh. Link the source inventory and methodology. List outstanding blockers and checks; distinguish `not tested` from `passed`.
