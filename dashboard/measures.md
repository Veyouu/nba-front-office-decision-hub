# Power BI measures — proposed, not executed

These DAX measures require the exact reporting tables and fields in [model_design.md](model_design.md); those tables are not yet built. Create each as a **measure**, not a calculated column. Format shares/gaps as percentages (a fraction of 0.01 = 1 percentage point), counts as whole numbers, and salary as USD. `SELECTEDVALUE` deliberately returns blank when the context does not identify one record; blanks are not zeros. Verify DAX syntax, filters and totals in the actual Power BI version before use.

## Player values

```DAX
Player Seasons = COUNTROWS ( 'Fact Player Value' )

Salary Available =
COUNTROWS ( FILTER ( 'Fact Player Value', NOT ISBLANK ( 'Fact Player Value'[Salary Share] ) ) )

Salary Coverage = DIVIDE ( [Salary Available], [Player Seasons] )

Player Minutes =
IF ( HASONEVALUE ( 'Dim Player'[Player Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Player Value'[Minutes] ) )

Player Performance =
IF ( HASONEVALUE ( 'Dim Player'[Player Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Player Value'[Performance] ) )

Player Salary Share =
IF ( HASONEVALUE ( 'Dim Player'[Player Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Player Value'[Salary Share] ) )

Player Expected Share =
IF ( HASONEVALUE ( 'Dim Player'[Player Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Player Value'[Expected Salary Share] ) )

Player Value Gap =
IF ( HASONEVALUE ( 'Dim Player'[Player Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Player Value'[Value Gap] ) )
```

Coverage is observed salaries divided by player-season rows. A positive gap means the salary baseline expected a larger cap share; it is not direct wins or a causal estimate. Individual measures intentionally return blank across players or seasons. Confirm the performance metric and its units before plotting.

## Team payroll and results

```DAX
Team Wins =
IF ( HASONEVALUE ( 'Dim Team'[Team Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Team Season'[Wins] ) )

Team Games =
IF ( HASONEVALUE ( 'Dim Team'[Team Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] ),
    SELECTEDVALUE ( 'Fact Team Season'[Games] ) )

Team Win Percentage = DIVIDE ( [Team Wins], [Team Games] )

Team Payroll Share =
IF ( HASONEVALUE ( 'Dim Team'[Team Key] ) && HASONEVALUE ( 'Dim Season'[Season Key] )
     && SELECTEDVALUE ( 'Fact Team Season'[Payroll Complete] ) = 1,
    SELECTEDVALUE ( 'Fact Team Season'[Payroll Share] ) )

Wins per Full Cap = DIVIDE ( [Team Wins], [Team Payroll Share] )
```

Win percentage adjusts the denominator for shorter seasons. Payroll share is only shown for a complete, comparable snapshot; teams can spend more than one cap. Wins per full cap is descriptive and season-length-sensitive; do not compare raw values across different-length seasons without normalization. The overview scatter uses win percentage vs payroll share, not this ratio, and neither proves that spending caused wins.

## Game and fatigue statistics

```DAX
Team Game Rows = COUNTROWS ( 'Fact Game Team' )

Distinct Games = DISTINCTCOUNT ( 'Fact Game Team'[Game ID] )

Game Wins =
COUNTROWS ( FILTER ( 'Fact Game Team', 'Fact Game Team'[Points] > 'Fact Game Team'[Opponent Points] ) )

Game Win Percentage = DIVIDE ( [Game Wins], [Team Game Rows] )

Average Game Margin =
AVERAGEX ( 'Fact Game Team', 'Fact Game Team'[Points] - 'Fact Game Team'[Opponent Points] )

Fatigue Estimate = SELECTEDVALUE ( 'Fact Fatigue Effects'[Estimate] )
Fatigue CI Low = SELECTEDVALUE ( 'Fact Fatigue Effects'[CI Low] )
Fatigue CI High = SELECTEDVALUE ( 'Fact Fatigue Effects'[CI High] )
Fatigue Complete Rows = SELECTEDVALUE ( 'Fact Fatigue Effects'[Complete Rows] )
Fatigue Game Clusters = SELECTEDVALUE ( 'Fact Fatigue Effects'[Game Clusters] )
Fatigue Missing Rows = SELECTEDVALUE ( 'Fact Fatigue Effects'[Missing Rows] )
```

The game measures count **team-game rows**, which total twice the number of complete games in an unfiltered league. Estimates and intervals are precomputed, observational model outputs; use a unique `Effect Key` in each visual's context so effects are not accidentally combined. Margin coefficients are points; logistic coefficients are odds ratios, not win-probability percentage points. Current game-clustered uncertainty does not capture repeated-team dependence.

## Backtest

```DAX
Selected Candidates = SUM ( 'Fact Backtest Fold'[Selected Count] )
Selected Outcomes = SUM ( 'Fact Backtest Fold'[Selected With Outcome] )
Selected Hits = SUM ( 'Fact Backtest Fold'[Selected Hits] )
Selected Missing Outcomes = SUM ( 'Fact Backtest Fold'[Selected Missing Outcome] )
Selected Hit Rate = DIVIDE ( [Selected Hits], [Selected Outcomes] )
Baseline Outcomes = SUM ( 'Fact Backtest Fold'[All With Outcome] )
Baseline Hits = SUM ( 'Fact Backtest Fold'[All Hits] )
Baseline Hit Rate = DIVIDE ( [Baseline Hits], [Baseline Outcomes] )
Hit Rate Difference = [Selected Hit Rate] - [Baseline Hit Rate]
```

Use only one model version and selection definition at a time. Rates exclude missing next-season outcomes; always show the excluded count. The comparator includes selected players, and recurring players weaken independence. The difference is descriptive and has no validated dependence-aware confidence interval yet. Never substitute synthetic fold results.

## Trade target board

Generate a disconnected numeric what-if parameter table named `Budget Parameter`, column `Budget Share`, in fractions (for example 0.00–1.00 with step 0.01); do not relate it to other tables. The slider is an upper limit on one player's salary as a share of that season's cap; it is not a team payroll or trade-matching calculation.

```DAX
Budget Limit = SELECTEDVALUE ( 'Budget Parameter'[Budget Share], 0.20 )

Candidate Salary Share =
IF ( HASONEVALUE ( 'Dim Scenario'[Scenario Key] )
     && HASONEVALUE ( 'Dim Season'[Season Key] )
     && HASONEVALUE ( 'Dim Player'[Player Key] ),
    SELECTEDVALUE ( 'Fact Candidate'[Salary Share] ) )

Candidate Gap =
IF ( HASONEVALUE ( 'Dim Scenario'[Scenario Key] )
     && HASONEVALUE ( 'Dim Season'[Season Key] )
     && HASONEVALUE ( 'Dim Player'[Player Key] ),
    SELECTEDVALUE ( 'Fact Candidate'[Value Gap] ) )

Candidate Eligible =
VAR Salary = [Candidate Salary Share]
VAR Gap = [Candidate Gap]
RETURN
IF ( HASONEVALUE ( 'Dim Contract Type'[Contract Type Key] )
     && HASONEVALUE ( 'Dim Scenario'[Scenario Key] )
     && HASONEVALUE ( 'Dim Season'[Season Key] )
     && HASONEVALUE ( 'Dim Player'[Player Key] )
     && SELECTEDVALUE ( 'Fact Candidate'[Eligible] ) = 1
     && NOT ISBLANK ( Salary ) && Salary <= [Budget Limit]
     && NOT ISBLANK ( Gap ) && Gap > 0, 1, 0 )

Board Top Five =
VAR CurrentPlayer = SELECTEDVALUE ( 'Dim Player'[Player Key] )
VAR Candidates =
    ADDCOLUMNS (
        ALLSELECTED ( 'Dim Player' ),
        "_BoardEligible", CALCULATE ( [Candidate Eligible] ),
        "_BoardGap", CALCULATE ( [Candidate Gap] )
    )
VAR TopPlayers =
    TOPN ( 5, FILTER ( Candidates, [_BoardEligible] = 1 ),
           [_BoardGap], DESC, 'Dim Player'[Player Key], ASC )
RETURN
IF ( NOT ISBLANK ( CurrentPlayer ) && [Candidate Eligible] = 1
     && CONTAINS ( TopPlayers, 'Dim Player'[Player Key], CurrentPlayer ), 1, 0 )
```

Place a unique player label on board rows, filter the table visual to `[Board Top Five] = 1`, and require a single season, scenario and contract category. Score is positive value gap, ranked only within the selected type; the player key breaks ties. Five rows are an upper limit: fewer qualifying players means fewer rows. Keep `unknown` separately labeled. The precomputed eligibility criteria must include the scenario's team situation and as-of date. A five-player list is a screening board, not proof of trade feasibility. Test `ALLSELECTED`, parameter behavior and ties in Power BI.


## ARC-only project measures — generated, not runtime-tested (2026-12-09)

The draft TMDL `_Measures` table in `NBA_Front_Office_Hub.SemanticModel` contains `Board rows` (count of player-season records in filter context), `Qualified rows` (count where the publisher's qualification flag is true), and `ARC rating` (the single ARC value in the current player-season context, otherwise blank). These are separate from the proposed salary/fatigue measures above. They have not been run in Power BI Desktop. Do not sum ARC across players or seasons.
