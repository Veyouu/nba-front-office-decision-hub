# Free-source, identity and venue follow-up — 9 December 2026

**Status: diagnostic progress; key Part 1 blockers remain.** Source rights do not follow automatically from a free download. No data were purchased, no account or subscription was created, and candidate records were not promoted into an analysis join.

## One-season game source with explicit sample terms

The [DunkAPI 2025–26 basketball season sample](https://huggingface.co/datasets/sportsdatahq/basketball-nba-wnba-ncaa-2025-26) says its sample may be used for personal, research and commercial projects, model training, and publication of attributed charts, findings and products. It requires credit **“Data: DunkAPI (dunkapi.com)”** and prohibits sharing or publishing the files or a copy of most of their contents as a dataset, feed or API. This is the publisher's stated permission for its sample; it is not confirmation of independent upstream provenance or rights over any other source. The sample is supplied as-is and is not updated. Preserve the raw download locally; it is excluded from Git. Do not commit a comparison file containing most of its content.

The file `data/raw/dunkapi/nba_2026_games.csv` was downloaded 2026-12-09; SHA-256 `1850f9490067bf24808b2b46586780342d2648d7c8aadf34017bd299f3e1d458`. The 1,322 rows comprise 1,230 labeled regular season, 85 playoff, six play-in and one Cup final. `src/compare_dunkapi_schedule.py` compares the 1,230 regular-season rows with the 2025–26 portion of the existing Cup-filtered schedule, on date, ordered home/away teams and both scores. All 1,230 have a unique strict candidate; none are unmatched on either side. Their venue text and neutral flags also agree in all 1,230 candidate pairs. The resulting detailed comparison is local and git-ignored.

**Limits:** Shared source provenance is possible; matching text may be a reflection of shared upstream data, not independent corroboration. Identical current venue names do not establish historic names or coordinates, or guarantee that a game was actually played there. The sample covers only one of eight target seasons and does not solve ESPN-derived source permissions, historical venue or salary gaps. Exact game-key agreement does not validate player identities or salary rows. It cannot establish home-court and travel features without further checks.

Reproduce with `python3 src/compare_dunkapi_schedule.py --output /path/to/new/review.csv --summary /path/to/new/summary.json`; both the downloaded sample and `data/processed/venue/regular_season_review.csv` must exist. The comparison refuses to overwrite outputs and fails on duplicate keys or unknown neutral flags. The accompanying tests use invented records.

## Remaining 22 unresolved player-season leads

`docs/identity_evidence_candidates_2026-12-09.csv` records public-source identity leads for the 18 names in the 22 salary-season rows that still lacked an exact-name or previously researched alias lead. It contains names, proposed NBA IDs and evidence links, **not salary amounts**. `src/review_identity_evidence.py` checks those leads against the existing local unresolved queue and ARC export; the output is a separate local candidate file.

All 22 rows now have a documented candidate ID, but that is not a certified workbook join. Six of the proposed IDs have a row in the same season of the ARC export; 16 do not. Absence from ARC is a coverage limitation, not evidence that the person did not exist or receive a salary. A candidate does not establish season-specific contract allocation, the workbook amount, source permission or an error-free identity. The 2,508 original exact-name candidates, earlier alias leads and all salary rows still need a documented approval process.

Examples showing why these checks matter:

- The workbook's `Jermerrio Jones` differs from the [Lakers' `Jemerrio Jones`](https://www.nba.com/lakers/player/1629203/jemerrio-jones); the league's [2018–19 call-up list](https://gleague.nba.com/nba-call-ups-from-the-2018-19-season) supports the Lakers association. This is a lead, not a verified salary record.
- The [Nets identified Cameron Thomas](https://www.nba.com/nets/news/breaking/2021/07/30/cameron-thomas-leads-brooklyn-nets-2021-nba-draft-class), and the [NBA profile](https://www.nba.com/player/1630560/bio) uses Cam Thomas. Three workbook seasons are affected.
- The Knicks [waived Luca Vildoza in October 2021](https://www.nba.com/knicks/knicks-waive-luca-vildoza); the Bucks [signed him in April 2022](https://www.nba.com/news/bucks-sign-guard-luca-vildoza). A player identity does not resolve which contract or team-snapshot salary belongs in each season.
- Washington's [2020 announcement](https://www.nba.com/wizards/cassius-winston-contract-childs-homesley-taylor-exhibit-10) identifies Caleb Homesley's Exhibit 10 signing. It does not verify the workbook amount or establish a qualifying regular-season player-impact row.
- Jeenathan Williams' [NBA profile uses Nate Williams](https://www.nba.com/stats/player/1631466/career); the [Portland signing](https://gleague.nba.com/news/jeenathan-williams-call-up-with-portland-trail-blazers) is contemporaneous. Sources have different names; the ID is still a review lead.

Reproduce with `python3 src/review_identity_evidence.py --output /path/to/new/review.csv`; the ignored earlier review queues and the ARC table must be present. This research does not amend the workbook or automatically join any row.

## Historical venue-location leads

The official [Data.gov Major Sport Venues catalog](https://catalog.data.gov/dataset/major-sport-venues) identifies the HIFLD dataset as public and links to U.S. government works guidance. The retrieved [ArcGIS mirror](https://services5.arcgis.com/HDRa0B57OVrv2E1q/ArcGIS/rest/services/Major_Sport_Venues/FeatureServer/0) is a separately hosted historical copy whose layer reports a 2021 last edit; the catalog's current 2022 metadata does not prove that this mirror is unchanged or that its coordinates are suitable for a particular game. Assess the mirror's chain of custody before treating it as a cleared production source.

The local response `data/raw/hifld/major_sport_venues_2021_mirror.json` has 824 features, no transfer-limit flag, and SHA-256 `545326840b8bc47b03a0e914244d758e10802cd56e00f0f8d9ebbe76a6ee5e37`. `src/review_hifld_venues.py` compares names and cities, including mirror alternate/former-name fields, against the existing local schedule review: 23 of 51 distinct source name/city/state combinations have a unique exact-name-and-city location lead; 28 have no such match. These are *venue-label combinations*, not 51 independently validated arenas. The comparison does not verify state or physical location, and source venue errors can cause a matching but wrong arena to be suggested. It cannot resolve newer venues, non-North-American locations, historical date validity, arena elevation, time zones or neutral status. Do not use the candidates for travel modeling without further checks.

Reproduction requires the exact local mirror JSON and Cup-filtered schedule. `python3 src/review_hifld_venues.py` writes a separate local review CSV and refuses to overwrite it.

## Remaining gates

- Salary for 2024–25 and 2025–26, consistent eight-season salary definitions and upstream modeling/publication rights remain unverified. No salary-value result or trade board is supported.
- All candidate identity joins, including the 22 leads above, remain unapproved. Six ARC overlaps do not validate their salary values.
- Earlier schedule venues include seven officially contradicted records and neutral-flag disagreements. The HIFLD mirror and 2025–26 sample do not resolve those historical discrepancies, coordinates, elevation or time-zone rules.
- ARC v2 is retrospective; its historical decision-date availability is unverified, so no leak-free out-of-sample NBA backtest is claimed.
- The sample's one-season license cannot be extended to the other seven seasons, or to salary and contract data. The full decision schema and final deliverables remain incomplete.
