# Power BI model design — specification only

**Status update 2026-12-09:** A separate single-table ARC model and web report exist; a three-table ARC PBIP prototype has been generated but its TMDL, DAX and Desktop rendering remain untested. The broader decision model is blocked. Real ARC descriptive findings exist; salary/fatigue prototypes have only synthetic tests. ARC SQL has been run against real data; the broader SQL schema has only synthetic checks. Salary and schedule use rights and complete coverage remain unresolved. A usable player value metric, confirmed contracts, real backtest, arena reference and team payroll data remain unavailable. Use only permitted, validated real data for a real report. Synthetic outputs must remain labeled test-only and must never appear as NBA findings.

## Reporting tables that must be built and validated first

These are proposed **import tables**, not tables or columns that currently exist in MySQL. Transformations and reconciliation must happen upstream, with source provenance and an as-of date. Do not fabricate them in Power BI from overlapping contract snapshots.

| Table | Grain / required fields |
|---|---|
| `Dim Player` | One canonical player: `Player Key` (unique), `Player Label` (unique display label). Reconcile source IDs; disambiguate duplicate names. |
| `Dim Team` | One team: `Team Key` (unique), `Team Label`. |
| `Dim Season` | One season: `Season Key` (end year, unique), `Season Label`, `Cap USD`. |
| `Dim Date` | One date: `Date` (unique, contiguous for intended period). Only games use this date relationship in this spec. |
| `Dim Arena` | One venue and validity period: `Arena Key` (unique), `Arena Label`, `Elevation M`. |
| `Dim Contract Type` | One validated category: `Contract Type Key` (unique), `Contract Type` (rookie scale, maximum, veteran minimum, other, unknown). Unknown is not an inferred type. |
| `Dim Scenario` | One documented team situation: `Scenario Key` (unique), `Scenario Label`, `As Of Date`, `Target Team Key`, `Criteria Version`. The scenario and criteria must be explicitly recorded. |
| `Fact Player Value` | One reconciled player-season and one chosen out-of-time model version: `Player Key`, `Season Key`, `Contract Type Key`, `Minutes`, `Performance`, `Metric Name`, `Salary USD`, `Salary Share`, `Expected Salary Share`, `Value Gap`, `Eligible` (1/0). Salary share and gaps are fractions of cap, not percentage points. `Value Gap` = expected minus observed. Null for unknowns. No team key is assumed for traded players. |
| `Fact Team Season` | One team-season: `Team Key`, `Season Key`, `Wins`, `Games`, `Payroll USD`, `Payroll Share`, `Payroll Complete` (1/0), `Payroll Basis`, `Snapshot Date`. Payroll share must use a verified season-matched, comparable payroll/cap definition; this table is not a sum of contract rows. |
| `Fact Game Team` | One team-game: `Game ID`, `Team Key`, `Opponent Team Key`, `Season Key`, `Date`, `Arena Key`, `Home Away`, `Points`, `Opponent Points`, `Back To Back`, `Games In 4 Days`, `Games In 6 Days`, `Travel Miles`. Features must derive from actual venues and correctly ordered local dates. Opponent team key is not actively related to `Dim Team`. |
| `Fact Fatigue Effects` | One model term × outcome × model version × analysis sample: `Effect Key` (unique), `Term Label`, `Outcome` (`Margin points` or `Win odds ratio`), `Estimate`, `CI Low`, `CI High`, `Complete Rows`, `Game Clusters`, `Missing Rows`, `Model Version`, `Sample Label`, `Uncertainty Method`. These are precomputed fitted model estimates; do not average across rows or apply slicers that cannot cause a refit. |
| `Fact Backtest Fold` | One season-N fold × one model version and selection definition: `Season Key`, `Model Version`, `Candidate Count`, `Selected Count`, `Selected With Outcome`, `Selected Hits`, `All With Outcome`, `All Hits`, `Selected Missing Outcome`. Only publish after definitions and data are validated. Rates are pooled from counts across nonoverlapping folds, not averaged from fold percentages; repeated players and overlapping comparator groups remain limitations. |
| `Fact Candidate` | One scenario × season × player, after a documented as-of-date screen: `Scenario Key`, `Season Key`, `Player Key`, `Contract Type Key`, `Salary Share`, `Value Gap`, `Position Role`, `Eligible` (1/0), `Eligibility Note`. Populate only with verified non-target roster status, position/role, salary and basic availability criteria as of the chosen date. Trade legality, player willingness and deal cost require separate review. |
| `Budget Parameter` | Disconnected numeric what-if table: `Budget Share` as a fraction of cap. Its generated parameter measure is not relied on; use the explicit measure in measures.md. |

## Relationships and filter behavior

All connections below are active, one-to-many, single-direction **from dimension to fact**. No fact-to-fact relationships or bidirectional filters.

| Dimension | Facts filtered |
|---|---|
| `Dim Player[Player Key]` | `Fact Player Value[Player Key]`, `Fact Candidate[Player Key]` |
| `Dim Team[Team Key]` | `Fact Team Season[Team Key]`, `Fact Game Team[Team Key]` |
| `Dim Season[Season Key]` | `Fact Player Value[Season Key]`, `Fact Team Season[Season Key]`, `Fact Game Team[Season Key]`, `Fact Backtest Fold[Season Key]`, `Fact Candidate[Season Key]` |
| `Dim Date[Date]` | `Fact Game Team[Date]` |
| `Dim Arena[Arena Key]` | `Fact Game Team[Arena Key]` |
| `Dim Contract Type[Contract Type Key]` | `Fact Player Value[Contract Type Key]`, `Fact Candidate[Contract Type Key]` |
| `Dim Scenario[Scenario Key]` | `Fact Candidate[Scenario Key]` |

`Fact Fatigue Effects` and `Budget Parameter` stay disconnected. `Dim Team` does not filter player values or candidates: a season-level team assignment can misstate traded players. Filter the board by `Dim Scenario`, not a general team slicer. Season filters affect backtest folds by N; they do not change precomputed fatigue estimates. Do not present a team/date-specific fatigue model when only a league-wide fit exists.

## Required load and relationship checks

1. Assert uniqueness of every dimension key, player-season, team-season, game-team, scenario-player-season and fatigue `Effect Key`; reject null foreign keys except explicitly permitted unknowns. Audit relationship orphans and no unexpected blank-member group.
2. Check exactly two mirrored team rows per completed game; count distinct games separately from team-games. Reconcile game and win totals to an independently permitted source.
3. Reconcile salaries, contract type and per-season cap for traded players without duplicating salary; inspect missing salary and uncategorized-contract rates. Reconcile payroll snapshots with their defined accounting basis; do not label incomplete payrolls as full payroll.
4. Assert scenario as-of date, current team, eligibility and salary; no future information in a historical decision. Ensure one model version, metric, training cutoff, fold definition and complete analysis sample per exported row. Match source/model outputs and season counts, including exclusions and attrition.
5. Verify all single-direction filters, total behavior, units, blanks and the five-row board in Power BI before calling the model validated. If any of these inputs or checks fails, leave the relevant page blocked rather than displaying test data as real data.
