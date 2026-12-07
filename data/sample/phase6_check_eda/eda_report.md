# Exploratory data report: SYNTHETIC TEST DATA — NOT NBA RESULTS

Descriptive counts only. Salary share is a fraction of the salary cap; a missing salary is not zero. Performance units depend on the documented source metric.

| Season end | Player-season rows | Salary share available | Missing salary share | Missing position |
|---|---:|---:|---:|---:|
| 2024 | 3 | 1 | 2 | 0 |

| Season end | Measure | Available | Missing | Minimum | Median | Maximum |
|---|---|---:|---:|---:|---:|---:|
| 2024 | minutes | 3 | 0 | 200 | 600 | 1000 |
| 2024 | performance | 3 | 0 | -0.4 | 0.2 | 2.5 |
| 2024 | age | 3 | 0 | 22 | 25 | 29 |
| 2024 | salary_share | 1 | 2 | 0.05 | 0.05 | 0.05 |

## Contract-type coverage

| Season end | Type | Rows |
|---|---|---:|
| 2024 | other | 1 |
| 2024 | unknown | 2 |

## Data quality and interpretation

- Player-season rows with missing salary: 2.
- Salary-only player-season keys: 1; inspect the paired quality report for keys.
- These counts do not prove identity matches, salary completeness, source accuracy, or coverage of all NBA players.
- Contract-type frequencies depend on the completeness of the classification; unknown is not a contract category.
- The performance distribution is meaningful only after its metric and units are verified.
- No fatigue or team-payroll analysis is possible without validated game, venue and payroll inputs.
- No salary model, predictive backtest, causal conclusion, or trade recommendation is produced here.
