# Methodology and decision definitions

This document records the current design, not verified NBA analysis. For operational details and code limitations see [Phase 2](phase2_cleaning.md), [Phase 3](phase3_eda.md), and [Phase 4](phase4_models.md).

## Units and eligibility

Proposed population: NBA regular-season player-seasons and team-games for the eight completed seasons 2018-19 through 2025-26, contingent on source coverage and rights. The unit for salary modeling is one player-season with a consolidated performance total and one reconciled annual salary share. A traded player may have multiple stints; do not duplicate season totals or salary. The fatigue unit is one team-game, paired with its opponent's row. Payroll uses team-season snapshots with a documented accounting basis and season-matched cap. COVID and neutral-site games need explicit handling.

A salary share is salary divided by the corresponding season's cap. The current baseline requires performance, age, position, minutes and a nonmissing salary share. The proposed minimum is 500 minutes; it is a design assumption, not an empirical finding. Record exclusions and assess sensitivity after permitted real data is available.

## On-court value and salary gap

VORP is a candidate because it combines an estimated box-score-based contribution above replacement with playing time. It does not directly capture all off-ball or tracking contributions. No eight-season VORP source has been cleared for the intended use; do not label another metric as VORP. Select and document an established, appropriately licensed metric before real model fitting.

The OLS baseline predicts salary share from contemporaneous season-N performance, age, position and minutes, with model training restricted to seasons before N. Predicted share minus observed share is the value gap. Positive gaps indicate salaries lower than the model expects, not that the player is proven to be underpaid in the open market. Compare model mean absolute error to the training-mean baseline. Contract type is used to stratify ranking, not as a predictor in the current prototype; a group labeled `unknown` remains unknown.

## N+1 backtest

Make the selection after N ends using the positive season-N gap, ranking within each contract group. Fit the same baseline through N and calculate the realized N+1 gap after N+1 ends. A hit is a positive realized gap, and the naive comparator is the hit rate among all eligible N candidates with observed N+1 outcomes, including selected candidates. Record selection, outcome denominators, missing outcomes and candidate counts. Examine an additional performance-change measure to avoid confusing stable salary with improved basketball production. Determine whether the threshold and hit definition should change before looking at real results.

This is a forward holdout by season, but N+1 predictors are used only for the ex-post outcome, not to make the N selection. Current Wilson intervals assume independent observations; repeated players and overlapping comparator groups violate that simple interpretation. Add dependence-aware uncertainty, contract-matched comparisons, explicit missing-outcome reasons and a final untouched holdout before drawing conclusions.

## Fatigue and team efficiency

Use actual game dates and venues, game windows including the current game, estimated straight-line distance between venues, date-aware time-zone offset changes and elevation; validate first-game and neutral-site treatment. Fit linear margin and logistic win models with pregame opponent strength, home status, season and stress features. Show coefficients, uncertainty, sample counts and exclusions. Existing game-clustered standard errors do not cover repeated-team dependence; address this before presenting inferential results. Associations do not imply that travel or rest caused a change in performance.

Compare team win percentage against verified team-season payroll as a share of the cap. Payroll definitions must account for snapshots, trades and components; payroll is not the sum of arbitrary overlapping contract rows. Any efficiency ranking must state its baseline and avoid comparing unadjusted win totals across seasons of different lengths.

## Trade screening

Before making a board, define team, decision date, role, eligibility, verified contract group, available budget and salary constraints. Select at most five candidates with positive model gaps who fit the stated criteria; separate contract types and disclose uncertain availability. Validate current roster, salary-matching, apron restrictions, assets, health and fit separately. A screen is not a completed trade evaluation.
