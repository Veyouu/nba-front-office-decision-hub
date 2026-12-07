# Phase 4 — model and backtest prototypes

**Status:** Tested on invented fixtures only. Real-model results and an NBA backtest are blocked by source usage rights, eight-season row-level coverage, source-specific cleaning and identity mapping, an established player metric, and real game/arena/contract features. No numerical results here describe the NBA. Phase 5 requires Yev's approval.

## Salary baseline

[src/models/value_backtest.py](../src/models/value_backtest.py) fits ordinary least squares (OLS) to salary as a fraction of the season cap, using the season's performance metric, age, minutes (per 1,000) and position. OLS finds a straight-line combination of those inputs that best fits earlier salaries. Position categories are learned from training data; unseen positions are excluded and counted. No imputation is performed. A proposed 500-minute cutoff, configurable via `--min-minutes`, is a design choice, not a data-validated threshold; review sensitivity after real data access. Missing salary, position or predictors exclude a player-season; examine those exclusions and source quality before interpreting results.

For each season N, the training data ends strictly before N. Predicted share minus observed share is the salary gap: a positive result says the model expected a higher salary. Model error is reported as mean absolute error (MAE, in cap-share units) against an intercept-only comparator equal to the training-set average salary share. MAE of 0.01 corresponds to one percentage point of the cap. Negative model predictions are not clipped; inspect them and residuals during real validation.

The model does not incorporate contract type as a predictor. Instead it ranks within reported contract categories; `unknown` remains its own group, not a reliable contract class. In each category it selects up to the top quarter of eligible candidates, restricted to positive gaps; the target count is rounded up. Ties are broken by player ID. Report category sizes and audit classification before using the ranking: tiny groups can select a single player and salary limits distort market comparisons.

## Backtest definition and leakage controls

The decision is made after season N finishes. At that point, calculate out-of-time N gaps and select positive-gap players within contract groups. For the N+1 outcome, refit the same OLS baseline on eligible rows through N, then calculate the realized N+1 gap using N+1 performance, age, minutes, position and actual salary once that season ends. A **hit** means the N+1 expected salary share exceeds actual salary share. This is an ex-post outcome, not a forecast made with N+1 data. This design tests persistence of an estimated market gap; stable multi-year salaries can make hits persistent without showing better basketball performance. The `selected_performance_improved` count is an additional unadjusted check against season-N performance persistence, not the primary hit metric.

Compare selected players' hit rate to the observed hit rate for **all** eligible N candidates with an observable N+1 outcome. The selected group is included in that comparator, and group composition can differ; this is a simple descriptive baseline, not a matched or independent control group. Output records selected and total candidates, outcome denominators, selected and overall missing outcomes, hits, rates and Wilson 95% intervals. Wilson intervals assume independent observations; players recur over years and the groups overlap, so these intervals cannot establish a significant difference. A real assessment needs dependence-aware uncertainty for the rate difference and a contract-stratified comparison. If N+1 is absent, below the minutes threshold, has a missing predictor or salary, or has a position unseen in the refitted model, that player is reported as missing outcome, not a failure or success. These causes are currently pooled; split them before real reporting.

What would change our mind: a persistent positive lift over the naive comparator across held-out future seasons and contract groups, with meaningful dependence-aware intervals, low and balanced missingness, and performance improvements relative to a prespecified persistence baseline. A small, unstable, negative or attrition-sensitive lift would weaken the claim. Do not choose the threshold or hit definition after seeing results. No complex model is included because no real out-of-sample evidence shows it beats the baseline.

## Fatigue prototype

[src/models/fatigue.py](../src/models/fatigue.py) fits linear margin and logistic win models using precomputed `home`, `back_to_back`, `three_in_four`, `four_in_six`, `travel_1000_miles`, `timezone_abs_hours`, `altitude_1000_m`, and `pregame_opponent_strength`, plus season indicators. The 3-in-4 and 4-in-6 flags include the current game. Miles are straight-line previous-game-venue distance; time-zone shift is the absolute date-aware difference in UTC offsets. Altitude is venue elevation in kilometers. The prior-opponent-strength feature must be calculated without using the current or later games. A neutral-site game needs an explicit policy before use; `home` is binary and cannot by itself distinguish neutral from away. First games without valid prior travel/rest features should remain missing and be counted as exclusions.

The function reports margin effects in points and win effects as odds ratios, with approximate 95% confidence intervals and counts of complete rows, excluded rows and game clusters. Standard errors cluster the two team observations by game; they **do not account for repeated teams across games**, so real analysis needs an appropriate additional team/time dependence strategy or sensitivity analysis. Complete-case exclusions, separate B2B/rest effects, collinearity, matchup symmetry, season disruptions, venue accuracy, and logistic separation must be investigated before real conclusions. Coefficients describe associations, not causal effects or percentage-point changes in win probability. No real fatigue features have been constructed or verified.

## Reproduce synthetic checks

From the repository root, install `requirements-models.txt` in a suitable environment, then:

```bash
python3 src/models/value_backtest.py --sample \
  --input data/sample/model_players.csv \
  --output data/sample/model_another_run
python3 -m unittest discover -s tests -v
```

Choose a new output folder. The output is explicitly labeled synthetic; do not publish its numbers as NBA findings. The fatigue prototype is exercised through the unit tests using the generator in `data/sample/model_fixtures.py`.

## Verification log — 2026-12-07

| Check | Result |
|---|---|
| Full unittest suite | Passed: 14 tests, including 6 model tests. |
| Synthetic salary/backtest CLI | Passed; created `data/sample/model_example/backtest.json`, labeled synthetic. |
| Chronology and leakage test | Passed on fixture: changing N+1 salaries did not change N selections or N salary MAE. |
| Missing N+1 outcome and duplicate key tests | Passed on fixture. |
| Fatigue estimates and interval ordering | Passed on synthetic generated game rows; no comparison with an independent statistics package or real data. |
| Real salary/fatigue models and out-of-sample NBA backtest | Blocked: no validated real inputs or confirmed usage rights. |
| Jupyter execution, MySQL, full end-to-end notebooks | Not verified; Jupyter command and MySQL unavailable. |

Before interpreting real results, validate source permissions, coverage and joins, metric comparability, contract categories, exclusions, time ordering, schedule-feature construction and dependence-aware uncertainty. Run a truly untouched time-held-out evaluation and record every failed check.

The CLI was rerun after adding candidate contract-category and ineligibility counts; the current-code example is `data/sample/model_example_v2/backtest.json`. The earlier `model_example/` output is retained and predates those additional fields. The full 14-test suite and Python compilation passed again after that change.
