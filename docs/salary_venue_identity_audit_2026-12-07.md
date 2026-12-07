# Salary, venue and identity follow-up

**Later update:** The original schedule Parquet files were subsequently parsed, revealing venue errors, and provider and alias research progressed. See [the blocker follow-up](blocker_followup_2026-12-07.md).

**Date:** 2026-12-07, Asia/Manila. This is a source and join-quality audit, not an NBA performance analysis. No salary or venue candidate below is a cleared production join.

## Salary availability and rights

The user-provided Mendeley workbook contains six target seasons through 2023–24, with uncertain upstream rights, salary definition and completeness as described in [the earlier audit](source_audit_2026-12-07.md). It does not include either 2024–25 or 2025–26.

| Candidate | Coverage evidence | Use decision |
|---|---|---|
| [2024–25 salary CSV](https://github.com/coder-data/NBA-Stats-Salaries-2024-2025/blob/main/NBA%20Salaries%202024-2025.csv) | A season-specific file is visible; provenance, population and accounting basis have not been independently confirmed. | No applicable license or upstream permission established; not acquired for analysis. |
| [2025–26 salary CSV](https://github.com/zalii00/nba-salary-analysis/blob/main/salaries_2025_26.csv) | Season-specific file contains player, team and salary columns. | No applicable data license or underlying source permission established; not acquired for analysis. |
| [NBA Player Value Analysis](https://github.com/LeeChien-Huang/NBA-Player-Value-Analysis) | Includes 2025–26 salary CSV and identifies Basketball Reference as a source. | [Sports Reference's data-use terms](https://www.sports-reference.com/data_use.html) need to be evaluated for the exact use; permission for modeling and public portfolio is not established. |
| [Bill Mill NBA data dictionary](https://github.com/llimllib/nba_data/blob/main/docs/DATA_DICTIONARY.md) | Describes team-season salary tables with NBA player IDs and documents null two-way salaries and traded/waived-player complications. | Salary source is Basketball Reference; no clearance or independently verified eight-season file coverage. It is an identity and accounting lead, not a rights-cleared substitute. |
| [SportsDataIO licensing FAQ](https://sportsdata.io/help/data-rights-and-licensing-questions) | Paid arrangements may cover models and derivative outputs, subject to agreement. | Ask provider about 2018–19 through 2025–26 player salary fields, definition, historical snapshots, modeling, dashboard, retention and publication before purchasing. No request has been sent. |

The candidate files are evidence of availability, not permission. Neither missing season has been acquired from a source with verified rights for this project. A publisher's open license covers only rights it can grant; it does not itself establish upstream permission. No source has confirmed completeness, as-of date, consistent salary measure, or treatment of two-way, traded, waived and partial-season contracts across all eight years.

## Player identity review

The generated [identity queue](../data/processed/identity/salary_identity_review.csv) has all 2,692 numeric salary rows in workbook sheets NBA18–NBA23. `src/identity_review.py` maps sheets provisionally by start year; it proposes candidates only for a unique normalized exact name within the source and season. Candidate IDs are checked for team evidence where HIB player-game minutes are available. Fuzzy suggestions are leads only. No identity is approved or automatically joined. The queue has 2,508 exact-name candidates and 184 unresolved rows; none of the proposed IDs is repeated within a season.

| Season | Exact-name candidates | Unresolved | Candidates with workbook team absent from recorded player-game teams |
|---|---:|---:|---:|
| 2018–19 | 369 | 81 | Not checked |
| 2019–20 | 428 | 18 | 10 |
| 2020–21 | 430 | 18 | 2 |
| 2021–22 | 421 | 27 | 4 |
| 2022–23 | 428 | 22 | 4 |
| 2023–24 | 432 | 18 | 0 |

The 2018–19 universe comes from a one-year ARC board, not a complete roster, and no team validation is available for that year. A team discrepancy can reflect trades, injury, contracts or differing snapshots. A unique name and team do not prove identity; resolve each candidate using independent season-appropriate evidence and document reviewers and decisions. The missing two salary years cannot be checked until acquired.

## Game and venue review

Eight original season schedule Parquet files from [SportsDataverse hoopR NBA data](https://github.com/sportsdataverse/hoopR-nba-data) were acquired via the GitHub connector, and Git blob hashes were verified. The files are stored locally under `data/raw/hoopr/schedules/`; they have not been independently parsed because this environment has no Parquet reader. The source asserts [CC BY 4.0](https://github.com/sportsdataverse/hoopR-nba-data/blob/main/LICENSE.md); the schedule is ESPN-derived and downstream rights have not been independently cleared. Do not publish the source files or present this as rights clearance.

| NBA season end year | File SHA-256 |
|---|---|
| 2019 | `f00e6ac49c47ac34168f0b932fad74b0b17f03230b39e67eaf02424e3109eae3` |
| 2020 | `402485c4c3638838eade99aeba795bc0dda869c29089a5062baa28a34bd3b752` |
| 2021 | `0c2eab5b22cc956646ac0351ddf6110d9527e46f4ee4d9200bf2945051688392` |
| 2022 | `e3a764147f108c6fb3883eaa5617234ab41aa95e668dd7eb9506616c8a953d2f` |
| 2023 | `9532db81a254b2ea9982111fbea970bb61ea34b6aa3fc4607b2cad17ba55c60b` |
| 2024 | `2069783562b531b91ee9ad6a85358761ad6a611ce3291a60ed124bb978969b63` |
| 2025 | `239829fdcf99629ee682bca4d6d0a6709b3c095be39c39f425664754ae1a979e` |
| 2026 | `b3884aa4aa276d1fcafc71b69394675904a968902068bff634932e5d7afacae4` |

For a readable comparison, physical lines 1–80,000 of the repository's `nba/schedules/nba_games_in_data_repo.csv` were fetched in 20 ranges with the same full-source Git blob SHA-1 `b1f68385272672cc8d7ffe5f7c78f0514d177254`. They were concatenated and parsed as CSV, including quoted multiline fields, then reduced to 15 named game and venue fields for 2020–2026 regular-season rows at `data/raw/hoopr/schedule_parts/regular_2020_2026_selected_fields.csv` (SHA-256 `64db489451bb8a829063efc4ac7bb995fd2dfc73fedf41cbc047d67399fb949d`). This is a derived partial extract, not the complete source. It was combined with the separately documented 80001–82000 extract. The combined extract has seven missing completed ESPN NBA-team games in 2019–20 compared with HIB; the full Parquet files may cover them, but that has not been verified.

`src/venue_review.py` compares the seven HIB seasons against those extracts on season, date, home and away teams and scores after explicit abbreviation normalization. [The queue](../data/processed/venue/game_venue_review_v2.csv) records NBA and ESPN IDs, venue fields and neutral flags. Of 8,289 HIB games, 8,274 have one strict candidate; 7 additional games have one candidate after allowing reversed home/away assignments or a one-day date difference; 8 have no candidate. No ESPN ID is assigned to two HIB games. All 8,281 candidates need review. There are 94 neutral-flag disagreements, including 88 bubble games recorded as neutral by HIB and non-neutral by ESPN. Those discrepancies are not adjudicated. The relaxed candidates require especially careful review, and the eight unmatched games remain open.

The earlier 2018–19 audit found 1,230 regular-season game records with venue names in the partial ESPN extract; those records lack a corresponding HIB season for ID reconciliation. Venue name presence does not validate physical location: historical ESPN venue names can reflect later naming changes. No venue coordinates, historical timezone/DST rules or elevation have been validated. A travel/fatigue analysis remains blocked until venue identities and temporal metadata, neutral status, game joins and use rights are resolved.

## Reproduction and boundary

With `openpyxl==3.1.5`, run `python src/identity_review.py` and `python src/venue_review.py` from the project root after moving existing output files aside: both scripts intentionally refuse to overwrite their outputs. The selected-field extract and previous partial extract must already be present. The strict and relaxed match counts are diagnostics, not evidence of complete venue correctness or NBA conclusions. The repository's 14 existing tests passed on this date, including tests that explicitly label synthetic inputs; no synthetic result was reported as an NBA finding.
