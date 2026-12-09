# Part 1 status — 9 December 2026

**Partial; blocked on data and rights.** A later temporary MySQL test is documented in the [follow-up](part1_followup_2026-12-09.md). No purchases or subscriptions were made. Nothing in this status converts a candidate source or match into a cleared input.

## Completed in this increment

- Created `data/powerbi/arc_player_season.csv` (3,179 rows), `arc_player.csv` (864 rows), and `arc_season.csv` (8 rows) from the publisher's frozen ARC v2 snapshot. The [table guide](../data/powerbi/README.md) includes source, license, changes, limitations, fields and keys. These are descriptive ARC-only tables; salary, game and decision tables do not exist.
- `src/build_arc_tables.py` validates the source checksum, season coverage and player-season uniqueness and refuses to overwrite existing outputs. `src/validate_arc_tables.py` independently checks every fact value and both dimensions against source data. Reconciliation reports 2,991 publisher-qualified rows. Three integration tests verify real-source reconciliation and detect changed values and missing players; the full suite passed 17 tests on 2026-12-09.
- `src/validate_arc_report.py` separately recalculates all eight published ARC report rows and its three-season rank-count statement from the frozen source. It passed.
- Corrected stale current-status claims in README, memo, dictionary and dashboard build guide. The previously checked Power BI web model is a separate single-table ARC model and was not changed by these exports.
- The [LUMA repository](https://github.com/lumahoops/NBA) publishes ARC outputs under CC BY 4.0; attribution is included with the extracts. [Hoops Nightly's license](https://hoopsnightly.com/data-license) explicitly excludes its underlying contracts, salaries, schedules and scores. The publicly described [Mr-Bridge salary dataset](https://huggingface.co/datasets/Mr-Bridge/nba-salary-cap-contracts-2016-2026) references HoopsHype and its card labels the license `other`; its description of eight-season coverage does not establish source rights or completeness. No new salary source was cleared as a result of this check.

## Open blockers and unfinished acceptance criteria

1. **Salary and contracts:** no confirmed free source for all eight seasons with adequate terms, consistent salary basis, completeness and publication/modeling rights. The local workbook has six seasons and uncertain upstream rights. Without this input, the salary model, contract splits, team payroll efficiency, trade board and salary backtest cannot be responsibly reported.
2. **Player identity:** 2,508 original exact-name salary candidates and 184 unresolved entries are not certified joins. Subsequent alias reviews are leads, not approval of salaries or identities. The missing two seasons have not been reconciled.
3. **Games and venues:** current ESPN-derived schedule rights are unconfirmed; seven source venues are contradicted, 94 neutral flags disagree across sources, and venue geography and historical dates are incomplete. The NBA Cup championship must be excluded from ordinary regular-season analysis. The fatigue analysis remains blocked.
4. **Time leakage:** ARC v2 is retrospective; its presence in later published files does not prove historical decision-time availability. Do not run a purported out-of-sample backtest with it until that issue is resolved.
5. **SQL:** At the earlier check no MySQL runtime was available. A subsequent temporary MySQL Community test executed the original schema with synthetic rows and reconciled a separate real ARC star schema; see the [follow-up](part1_followup_2026-12-09.md). The broader salary/game model still needs real inputs and validation.
6. **Remaining project deliverables:** real-data salary and fatigue analysis, independently verified decision findings, trade targets, three decision case studies, finished memo and interview answers, full Power BI exports and their reconciliation remain incomplete. Existing interview content describes the prototype. Part 2 PBIP/report work has not been started.

## Verification

Run `python3 -m unittest discover -s tests -v` , `python3 src/validate_arc_tables.py`, and `python3 src/validate_arc_report.py` from the project root with the frozen ARC raw source present. Source-dependent integration tests skip when it is missing; the separate reconciliation command then cannot run. The existing `.gitignore` excludes `data/raw/` and `data/processed/`, so a clean clone must acquire the documented raw input separately. The published, attributed ARC extract itself is tracked. At the earlier check SQL, DAX and Desktop rendering were not verified; the later MySQL checks are documented in the follow-up. DAX and Desktop rendering remain unverified.
