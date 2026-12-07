# Power BI: retrospective LUMA ARC v2 page

This is an optional first page for the project using real, freely licensed data. It does not replace the salary, fatigue, trade-board or backtest pages. No `.pbix` has been created or validated in Power BI.

## Import

From the project root run `python3 src/export_luma_powerbi.py`, or use the already prepared `data/processed/luma_powerbi/arc_v2_player_season.csv`. The script refuses to overwrite existing output. Import it as `ARC`; its 3,179 rows represent unique player × season rows from the LUMA one-year boards, 2018–19 through 2025–26. Preserve `player_id` and `season` as **text**. Set `games` and `source_rank` to whole numbers; the four per-100 columns to decimal numbers; and `qualified` to true/false after checking the import converts its lowercase text values. Keep `source_team` as a source label, not a transaction-stint history.

Add a single-select season slicer and a table containing `source_rank`, `player_name`, `source_team`, `games`, and `arc_per_100`; filter the table to `qualified = TRUE`. Add a card for the number of qualified rows in the selected season. Sort the table by the source rank, and label the metric **ARC v2 per 100 possessions, LUMA**. Show the 2018–19 through 2025–26 season explicitly.

Example measure (after the field type is confirmed as Boolean):

```DAX
Qualified board rows =
CALCULATE ( COUNTROWS ( ARC ), ARC[qualified] = TRUE () )
```

Do not total ARC across players or seasons: it is a per-possession rating and rows are not additive. Do not interpret ranking as salary value or a trade recommendation. The source contains blank `min` and `mpg` for all eight target seasons, so no minutes measure is included.

Place the following source and limitations text visibly on the page: “Source: LUMA Basketball Research, ARC v2, https://lumahoops.org, © 2026 Court Share LLC, CC BY 4.0. One-year qualified board, filtered from the published data. Retrospective model; not confirmed available at the time. Coverage and qualification thresholds are not independently established.” Link to the [full retrospective](../reports/luma_arc_v2_retrospective.md) and [license](https://creativecommons.org/licenses/by/4.0/). The license carries no warranties.

## Manual verification in Power BI

1. Confirm 3,179 imported rows, eight distinct season labels and no duplicate `(season, player_id)` keys; source-qualified rows total 2,991 across eight seasons. Check the one-season filter and Boolean conversion before applying the measure.
2. For 2025–26, confirm 414 board rows, 393 qualified and rank 1 Victor Wembanyama, ARC 12.10, 64 games. For 2018–19, confirm 389 board rows, 371 qualified and rank 1 Giannis Antetokounmpo, ARC 9.84, 72 games.
3. Confirm a season slicer changes the table and count, blank/unknown values are not shown as zero, and the disclaimer and attribution remain visible.
4. Save a `.pbix` only after those checks pass in Power BI. This workspace provides a data extract and guide; it does not claim a tested `.pbix` or validated DAX.
