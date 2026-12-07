# Retrospective NBA player impact: LUMA ARC v2

**Status:** Real source data; descriptive only. Eight completed seasons, 2018–19 through 2025–26.

This report describes the highest-ranked qualified player on each one-season ARC v2 board in the frozen source. ARC is LUMA’s estimated per-100-possession impact measure, not salary value, wins, VORP, or a direct measure of trade value. The qualification field is the publisher’s; its exact threshold has not been independently verified. Player-season coverage is incomplete relative to an NBA-wide player census.

| Season | Board rows | Qualified rows | Rank 1 on qualified board | Team in source | Games | ARC v2 |
|---|---:|---:|---|---|---:|---:|
| 2018-19 | 389 | 371 | Giannis Antetokounmpo | MIL | 72 | 9.84 |
| 2019-20 | 362 | 341 | Kawhi Leonard | LAC | 57 | 11.45 |
| 2020-21 | 394 | 359 | Kawhi Leonard | LAC | 52 | 9.60 |
| 2021-22 | 408 | 383 | Nikola Jokić | DEN | 74 | 12.56 |
| 2022-23 | 405 | 384 | Nikola Jokić | DEN | 69 | 11.31 |
| 2023-24 | 396 | 374 | Nikola Jokić | DEN | 79 | 11.52 |
| 2024-25 | 411 | 386 | Shai Gilgeous-Alexander | OKC | 76 | 13.82 |
| 2025-26 | 414 | 393 | Victor Wembanyama | SAS | 64 | 12.10 |

The source lists Nikola Jokić first in 3 of these eight season boards. This is a count of ranks in one model, not proof of overall superiority or cost effectiveness.

## Interpretation and limits

- The boards were generated retrospectively with a later model version; they are not verified information available at each historical decision date. Do not use them as a leakage-free backtest input.
- ARC is an estimate with model error; a rank or decimal difference does not establish a statistically significant difference. It combines production and estimated lineup impact, and separates neither causality nor scouting context.
- Board inclusion, the publisher’s qualification rule, games played, and changes in team context affect comparisons. The team field is the source label, not a reconstruction of every traded-player stint.
- No salary, cap, contract, age, position, trade feasibility, or payroll dataset is joined. This output does not resolve the original contract-value or fatigue questions.

## Source and reproducibility

Source: [LUMA Basketball Research](https://lumahoops.org), [NBA repository](https://github.com/lumahoops/NBA), ARC v2 `arc_season_boards.csv`; © 2026 Court Share LLC; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This report selects one-year rows, counts source rows and displays the qualified rank-1 record for each target season; it modifies the published data by filtering and summarizing it. The license carries no warranties. The source CSV was acquired 2026-12-07, SHA-256 `e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7`.

Run `python3 src/luma_descriptive.py` from the project root. The script validates the source hash, player-season uniqueness, one rank-1 row per season and ordering; it refuses to overwrite an existing report.
