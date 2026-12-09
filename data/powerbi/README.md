# ARC v2 descriptive tables for Power BI

These three UTF-8 CSV files are a **partial data deliverable**, not the finished front-office model. They contain real, retrospective player-impact estimates, not salaries, contract value, team payrolls, trade advice, fatigue effects or a backtest. No synthetic data is included.

| File | Grain | Key | Rows |
|---|---|---|---:|
| `arc_player_season.csv` | One player and season in the publisher's one-year ARC v2 board | (`season`, `player_id`) | 3,179 |
| `arc_player.csv` | One publisher player ID | `player_id` | 864 |
| `arc_season.csv` | One NBA season | `season` | 8 |

Join `arc_player.player_id` to `arc_player_season.player_id`, and `arc_season.season` to `arc_player_season.season`, one-to-many. Set player IDs and seasons to **text**. `season_start_year`, `games` and `source_rank` are whole numbers; the four `*_per_100` fields are decimal numbers; `qualified` is a boolean. There are no date columns. `source_team` is the publisher's season label, not a verified list of traded-player stints. `qualified` is the publisher's flag; its threshold has not been independently verified. `source_rank` is the source board's ranking, not salary value. Preserve source attribution in any visual.

ARC is an estimated player impact per 100 possessions, not wins or salary value. The archive is a later, retrospective model release. Its historical records are not verified to have been available at the corresponding historical decision dates and must not be used as a leakage-free predictive backtest. Board membership is not a complete NBA player census, and source minutes and minutes per game are missing. See `reports/luma_arc_v2_retrospective.md` for further limitations.

**Attribution:** Adapted from LUMA Basketball Research, © 2026 Court Share LLC, [LUMA NBA repository](https://github.com/lumahoops/NBA), ARC v2 season boards, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The adaptation filters one-season boards for 2018–19 through 2025–26, renames columns, converts the qualification flag to lowercase, adds a constant model label, and splits player and season fields into dimensions. Source acquired 2026-12-07; SHA-256 `e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7`. No endorsement by the publisher is implied; the license provides no warranty.

From the project root, `python3 src/validate_arc_tables.py` compares every fact value and both dimension tables to the frozen raw source. To regenerate without overwriting these files, use `python3 src/build_arc_tables.py --output /path/to/new/empty/folder`; then validate with `python3 src/validate_arc_tables.py --folder /path/to/new/empty/folder`. The raw source is excluded from Git, so it must be obtained separately and match the documented checksum. The pre-existing single-table Power BI web model is not automatically updated by these files.

To check the eight descriptive report rows and its rank-count headline against the raw snapshot, run `python3 src/validate_arc_report.py`.
