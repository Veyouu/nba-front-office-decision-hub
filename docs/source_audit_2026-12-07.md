# Source audit: salary workbook and 2018-19 schedule

**Follow-up:** For the later eight-file schedule acquisition, venue reconciliation, identity review queue and missing-season salary search, see [salary, venue and identity follow-up](salary_venue_identity_audit_2026-12-07.md). The original audit below records the earlier state of the work.

**Date:** 2026-12-07 (Asia/Manila). Counts are source-quality diagnostics, not player-value findings. The workbook was opened read-only; no cells were changed. Rights, source completeness and a time-safe player metric remain unresolved for the intended public portfolio and predictive backtest.

## Salary workbook

- **File:** `data/raw/salary/Annual salaries of athletes from 10 professional sports (2014_2023).xlsx` (the local filename uses an underscore where the displayed publisher title uses a dash). **Received:** user-provided 2026-12-07. **SHA-256:** `933019aadafb33049698495090279d36161d698bdb4460204c29601b22301be4`.
- **Publisher:** Thitithep Sitthiyot, [Mendeley Data v1](https://data.mendeley.com/datasets/38wkcb4pwb/1), DOI 10.17632/38wkcb4pwb.1. The dataset landing page states CC BY 4.0. Workbook metadata says the original source was Spotrac Player Rankings, accessed 28 April 2024. CC BY requires attribution and applies only to rights the contributor can grant; the upstream source's permissions for this specific model and public portfolio are not established. This is a rights question, not a finding that the workbook is prohibited.
- **Structure:** ten NBA sheets `NBA14`–`NBA23`, containing rank, name, team/position text and reported salary in US dollars. There are no stable player IDs, age, contract-type flags, guaranteed amounts or cap-hit definition in these sheets. The workbook does not explain whether figures are salary, cap hit, or annual cash in the accounting sense, despite the general salary label. Verify with the source before comparison or team payroll aggregation.
- **Season naming:** `NBA18` is provisionally mapped to 2018-19 and `NBA23` to 2023-24, with intervening sheets mapped by start year. The top-listed salary in both sheets agrees with the corresponding entries in [Yahoo Sports' salary-by-season list](https://sports.yahoo.com/highest-paid-nba-players-season-204319525.html); this is a spot check, not proof of every row's timing, and the latter list partly uses the same underlying salary sources. This mapping requires broader reconciliation before use.

| Workbook sheet | Proposed season | Numeric salary rows | Unique normalized-name matches to HIB player file | Salary rows without a unique name match |
|---|---|---:|---:|---:|
| NBA18 | 2018-19 | 450 | Not tested — HIB player file lacks this season | Not tested |
| NBA19 | 2019-20 | 446 | 428 | 18 |
| NBA20 | 2020-21 | 448 | 430 | 18 |
| NBA21 | 2021-22 | 448 | 421 | 27 |
| NBA22 | 2022-23 | 450 | 428 | 22 |
| NBA23 | 2023-24 | 450 | 432 | 18 |
| Not present | 2024-25 | 0 | — | — |
| Not present | 2025-26 | 0 | — | — |

Each numeric-salary row has a nonblank player name and team/position text. No duplicate normalized player names were found within the six salary sheets. Matching means only exact equality after lowercasing, accent removal and removal of non-alphanumeric characters; it is a diagnostic, not an identity-certified join. The HIB player universe can differ from the salary universe, so an unmatched row is not automatically an error. Each source's 446–450 rows suggest possible truncation or selection; its ranking and eligibility rules are not documented and completeness is **not** established. Do not fill unlisted players with minimum salary or assume a complete payroll. Compare source rows, team/position, transactions and IDs through a reviewed crosswalk.

## 2018-19 game schedule: partial source extract acquired

- **Publisher:** [SportsDataverse hoopR NBA data](https://github.com/sportsdataverse/hoopR-nba-data), ESPN-derived; repository [license](https://github.com/sportsdataverse/hoopR-nba-data/blob/main/LICENSE.md) states CC BY 4.0. ESPN/Disney upstream rights and intended public use need independent clarification. This is not a rights clearance for all downstream material.
- **Acquired:** 2026-12-07 via the GitHub connector. A range from the repository's `nba/schedules/nba_games_in_data_repo.csv` (full upstream Git blob SHA-1 `b1f68385272672cc8d7ffe5f7c78f0514d177254`) was fetched as physical lines 80001–82000. The initial incomplete CSV record was removed and the separately fetched original header was prepended. The resulting file [nba_games_partial_lines_80001_82000.csv](../data/raw/hoopr/nba_games_partial_lines_80001_82000.csv) is explicitly a **partial extract**, not the complete original. Its SHA-256 is `88540f973a1086498ab572cb691dc50e5eeee02ac13c3179af571cd33efffa52`; it cannot be compared to the full source blob hash. It contains 1,497 parsed records across 2017-18, 2018-19 and 2019-20, including playoffs.
- **2018-19 check:** 1,314 rows carry season end-year 2019. Of 1,232 labeled regular-season rows, two contain non-NBA All-Star teams and were excluded *in the audit only*. The remaining 1,230 have distinct game IDs, 30 recognized NBA teams, each with 82 games, and no blank venue names. NBA's [2018-19 schedule announcement](https://www.nba.com/news/nba-schedule-2018-19-revealed-official-release) corroborates the season context; the league [states an 82-game regular season](https://www.nba.com/news/faq). These checks support coverage of regular-season games, not the accuracy of every score, venue, neutral flag or timestamp. No cleaning/export of the 1,230 rows has been applied to the extract.
- **Cross-source boundary:** the other seven game seasons are from `hib_games.csv`, whose NBA IDs and abbreviations do not match the ESPN-derived extract by construction. Reconcile team identities, game records, dates, neutral status and different seasonal definitions before combining. The HIB game data lacks venues; the 2018-19 extract alone does not solve venue-based travel for the remaining seasons. Arena coordinates, elevation and time-zone validity remain unbuilt.

## Remaining source and rights gaps

1. **2024-25 and 2025-26 player salaries:** no verified dataset with clear portfolio and modeling rights has been acquired. A [2024-25 GitHub salary CSV](https://github.com/coder-data/NBA-Stats-Salaries-2024-2025/blob/main/NBA%20Salaries%202024-2025.csv) and a [2025-26 salary-prediction project](https://github.com/Drew-Zeimetz/nba-salary-prediction) were located, but neither establishes appropriate rights for their underlying salary data; the latter identifies Basketball Reference as its source. Do not treat a downloadable CSV or a code license as permission.
2. **Licensed fallback:** [SportsDataIO's licensing FAQ](https://sportsdata.io/help/data-rights-and-licensing-questions) says commercial agreements can cover statistical models and derived outputs subject to the use case; its personal Discovery Lab has narrower terms and free access to last season, not demonstrated eight-season salary coverage. Verify salary-field availability, historical range, costs, display and retention rights before any purchase or sign-up. [Sports Reference's data-use page](https://www.sports-reference.com/data_use.html) points to Spotrac for contract data; determine whether Spotrac can provide an appropriate research or portfolio license. No provider has been contacted and no permission was obtained.
3. **Historical salaries:** confirm upstream Spotrac-derived rights for the Mendeley workbook and establish salary basis, selection and historical timing. Uploader CC BY 4.0 is meaningful but does not itself establish that the uploader could license all upstream rights. Do not redistribute raw source data while that is unresolved.
4. **Game data:** despite a regular-season row count for all eight seasons across two sources, field-level validation, ID reconciliation, venue coverage for seven seasons, arena metadata and upstream use rights remain outstanding. No causal fatigue inference is supported.
5. **Predictive backtest:** ARC v2 contains the eight seasons but is a retrospective model version; its underlying fitting cutoff for every season is not confirmed. An actual time-aware model needs information available at the decision date. Do not use post-hoc historical ratings as if they were contemporaneous.

## Reproduce the read-only audit

Install `requirements-source-audit.txt` in an environment with Python, or use the existing desktop runtime:

```bash
/Users/yev/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 src/audit_real_sources.py
```

The script reads the workbook, existing HIB player names and the partial schedule extract, and prints aggregate coverage checks. It does not change the inputs, create a join, prove completeness, or clear source rights. The documented checks ran successfully with openpyxl 3.1.5. Independently reviewed player matches and salary/venue reference data are still required.
