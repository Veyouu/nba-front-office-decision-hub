# Blocker follow-up: licensing, schedules and identity

**Further update:** The 12 remaining special-venue outliers were corroborated in [special venue evidence](../data/processed/venue/special_venue_evidence.csv) against NBA reporting or gamebooks; the seven contradictory source venues remain separately flagged. Neutral-site definitions and the full venue review remain open. A [second alias review](../data/processed/identity/researched_aliases_additional.csv) documents another 32 previously unresolved rows, for 71 evidence-backed aliases in total. A [cross-season name review](../data/processed/identity/cross_season_name_review.csv) produces 91 additional unapproved exact-name leads; after the 32 additional aliases, 22 rows still lack either type of lead. These counts do not certify salary rows or earlier exact-name matches. With user authorization, a [provider inquiry](provider_inquiry_draft.md) was sent on 2026-12-07; no reply or rights have yet been received.

**Additional free-data work:** The [ARC Power BI guide](../dashboard/luma_arc_powerbi.md) and a local 3,179-row, eight-season source-derived extract are ready for manual import; no `.pbix` or DAX has been validated. The archived v2 board's `min` and `mpg` fields are blank for all 3,179 target rows, so this export does not fill them with guesses. [International venue crosswalk evidence](international_venue_crosswalk.csv) documents six source IDs for three physical arenas; geographic coordinates, time zones and full venue validation remain outstanding. No purchase or subscription is authorized.

**Date:** 2026-12-07, Asia/Manila. Source checks only; no statistical findings are reported. This document updates [the previous follow-up](salary_venue_identity_audit_2026-12-07.md).

## Licensed salary providers

| Provider | Evidence of salary access | What still needs provider confirmation |
|---|---|---|
| Stats Perform | Its [STATS API documentation](https://developer.stats.com/io-docs) lists league-wide and individual NBA salary endpoints with a season-start-year parameter, and says an API key and secret are required. Its [pricing and licensing FAQ](https://www.statsperform.com/faqs/stats-perform-faqs-pricing-licensing/) describes custom licensing by competition and data level. | Actual availability and completeness in 2018–19 through 2025–26; salary basis, snapshots, NBA ID mapping, historical retention, fees, and rights to model, display and publish derivatives. Endpoint parameters alone do not prove coverage or permission. |
| Sportradar | Its [NBA player profile](https://developer.sportradar.com/basketball/reference/nba-player-profile) documents a current annual salary; the [change log](https://developer.sportradar.com/basketball/reference/nba-change-log) dates its addition to August 2025. Its [terms](https://developer.sportradar.com/sportradar-updates/page/terms-and-conditions) describe an Expanded History product subject to an order form. | Whether the salary field itself is historical and includes all eight seasons; specific definitions, snapshots, cost and license rights. Expanded historical sports data does not by itself prove historical salary coverage. |
| SportsDataIO | Its [licensing FAQ](https://sportsdata.io/help/data-rights-and-licensing-questions) describes use-case-dependent rights for models and derived products. | Confirm that NBA contract salary, rather than fantasy salary alone, is supplied for each target season, with data dictionary, price and applicable license. |

An inquiry was sent to Stats Perform on 2026-12-07; no order or subscription has been placed, no license granted and no licensed salary rows received. The request asks about eight-season coverage and stable NBA IDs, salary definition and contract treatment, costs, modeling, public dashboard, publication and retention rights. See [the inquiry record](provider_inquiry_draft.md).

[Hoops Nightly's explicit data license](https://hoopsnightly.com/data-license) covers its own analytics under CC BY 4.0 but expressly excludes underlying contracts and salary figures. Its open-data notice therefore does not resolve this project's underlying salary rights or establish eight-season salary coverage.

## Eight original schedule files parsed

`src/parse_schedule_parquet.py` reads the eight hash-documented original files using PyArrow 26.0.1 and writes a separate 15-field [local extract](../data/processed/venue/parquet_schedule_selected.csv). Raw Parquet files are unchanged. The reader was installed in a temporary directory; a reproducible dependency is listed in `requirements-schedule-audit.txt`. Only completed games labeled season type 2, with recognized NBA team abbreviations, are retained in this diagnostic extract. The counts below are source rows, not independently verified full coverage.

| Season | Completed NBA-team rows | Distinct game IDs | Blank venue ID/name |
|---|---:|---:|---:|
| 2018–19 | 1,230 | 1,230 | 0 / 0 |
| 2019–20 | 1,059 | 1,059 | 0 / 0 |
| 2020–21 | 1,080 | 1,080 | 0 / 0 |
| 2021–22 | 1,230 | 1,230 | 0 / 0 |
| 2022–23 | 1,230 | 1,230 | 0 / 0 |
| 2023–24 | 1,231 | 1,231 | 0 / 0 |
| 2024–25 | 1,231 | 1,231 | 0 / 0 |
| 2025–26 | 1,231 | 1,231 | 0 / 0 |

The final three counts include one NBA Cup championship each (ESPN IDs `401607495`, `401734908`, `401809839`); the HIB game source does not contain them. The [NBA states](https://www.nba.com/pacers/news/pacers-learn-group-draw-for-2025-nba-cup) championship games do not count in regular-season standings. Retaining an ESPN regular-season label without applying the intended analytical definition would add an extra game. The extract preserves the original labels; do not treat it as an analysis-ready regular-season table.

## Game matching and venue audit

`python src/venue_review.py --parquet-extract` produces [the v3 comparison](../data/processed/venue/game_venue_review_v3.csv), which preserves the NBA and ESPN IDs and both neutral flags. Of 8,289 HIB games in the overlapping seven seasons, 8,278 have one candidate matching season/date/teams/scores, and 11 have one candidate after allowing reversed home/away or a one-day date difference. The full files account for all eight previous unmatched games. No ESPN candidate ID is reused. These are **game-identity candidates**, not validated venues. Four of the relaxed cases have a one-day date discrepancy; the other seven reverse home and away. There are still 94 disagreements between the sources' neutral flags. The 2018–19 records have no matching HIB season for game-ID comparison.

A subsequent non-neutral home-team/season modal-venue screen flags 19 games in the seven-season comparison. It is a diagnostic, not proof that all other venues are correct; teams can legitimately host special games away from their usual arenas. Official NBA reports directly contradict the stored ESPN-derived venue for seven flagged games: six in February 2020 and a Toronto–Chicago game in April 2021. The source reports those at other cities, although league reports locate them in Portland, San Francisco, Los Angeles, Atlanta, Memphis, Phoenix and Tampa. [The outlier queue](../data/processed/venue/venue_outlier_review.csv) retains the original source, documented alternative and individual evidence links. Twelve other outliers need review; some may be legitimate special-site games. The same screen identified zero outliers in 2018–19, but that is not an independent verification of its venues.

The erroneous venue fields also show that strict game-key equality is insufficient to establish location. Historical names can be updated after the event. Bubble court-level venue identities, neutral classification, travel coordinates, timezones and elevation remain unresolved. ESPN-derived upstream rights are still unverified despite the repository's CC BY 4.0 notice. Do not feed the queue directly to travel/fatigue modeling.

## Evidence-backed player aliases

Eight manually researched name aliases cover 39 rows that had been unresolved by exact-name matching: Jimmy Butler, Mohamed Bamba, Ishmael Smith, Louis Williams, Nicolas Claxton, Nah'Shon Hyland, Kenyon Martin Jr. and Sviatoslav Mykhailiuk. [The alias review](../data/processed/identity/researched_aliases.csv) records NBA IDs, evidence links and season/team checks: 34 have matching team evidence in player-game minutes, while five lack such evidence (including 2018–19, for which HIB minutes are absent). The aliases identify a person; they do not certify the workbook's salary, team attribution, completeness or rights. They do not alter the original review queue or automatically join any records. The other 145 formerly unresolved rows, all previously exact-name candidates, and missing-season identities remain to be reviewed.

## Reproduce

Install `requirements-schedule-audit.txt`, then run `python src/parse_schedule_parquet.py`, `python src/venue_review.py --parquet-extract`, `python src/audit_venue_outliers.py` and `python src/review_identity_aliases.py`. Each writes a new file and refuses to overwrite an existing output; preserve existing files or use a fresh working copy. The scripts create review artifacts, not approved joins.
