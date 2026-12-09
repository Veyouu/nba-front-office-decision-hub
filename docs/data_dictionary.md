# Data dictionary — proposed, not source-verified

These are project contracts, not claims about real source columns. Season is the four-digit year in which the season ends. Fields, crosswalks, units and null rates must be checked against permitted actual files before ingestion.

## Standardized input CSVs

`stats.csv`: one row per player × season, already consolidated across teams. `player_id` (string, canonical and nonblank); `season` (four-digit end year); `player_name` (nonblank); `team_id` (optional, descriptive only; blank for multi-team totals); `minutes` (nonnegative season total); `performance` (numeric, with metric and source documented outside this file); `age` (positive); `position` (string, may be blank). The prototype does not infer season totals from traded-player stints.

`salaries.csv`: one row per player × season; same canonical `player_id` and `season`; `salary_usd` (nonnegative USD, may be blank); `cap_usd` (positive USD when salary is present); `contract_type` (`rookie_scale`, `maximum`, `veteran_minimum`, `other`, `unknown`, or blank mapped to unknown). Salary and cap must use comparable, documented source definitions. Resolve multiple salary records and player identity before ingestion; do not invent a mapping. Blank salary is not zero.

## Cleaning outputs

`player_season.csv` contains the stats columns above plus `salary_usd`, `cap_usd`, `salary_share` (salary / cap, a fraction; multiply by 100 for percentage), and `contract_type`. Missing salaries produce blank salary, cap and share, and unknown contract type. `quality_report.json` gives input/output row counts, matched count, missing salary keys and salary-only keys. An unmatched key can indicate either absent data or an unresolved identity and requires investigation.

## Proposed MySQL tables

Keys are surrogate IDs unless described otherwise. Foreign keys refer to corresponding dimension keys; null means unknown or unavailable, never zero.

| Table | Grain and fields |
|---|---|
| `dim_player` | One canonical player. `player_key`, unique `source_player_id` (after reconciliation), `player_name`. Additional source ID crosswalk needed when actual source formats are known. |
| `dim_team` | One team identity: `team_key`, unique `source_team_id`, `team_name`. Historical names and relocations require source-aware mapping. |
| `dim_season` | One season: `season_key` (end year), `season_label`, `salary_cap_usd`. |
| `dim_date` | One calendar date: `date_key`, `calendar_year`, `calendar_month`. |
| `dim_arena` | One venue validity period: `arena_key`, `venue_name`, `valid_from`, `valid_to` (inclusive if supplied), `latitude`/`longitude` (decimal degrees), `elevation_m`, `timezone_iana`, `source_url`. Prevent overlapping periods through load validation. |
| `fact_player_season` | One player-season total: `player_key`, `season_key`, `minutes`, `age`, `position`, `performance_metric_name`, `performance_value`, `expected_salary_share`, `value_gap`, `model_version`. Modeled columns remain null until Phase 4. No single team is assigned to a multi-team season. |
| `fact_contract` | One source contract allocation/snapshot: `contract_key`, unique `source_record_id`, `player_key`, nullable `team_key`, `season_key`, nullable `snapshot_date`, `salary_usd`, `salary_basis`, `contract_type`, `source_url`. Rows may overlap and cannot safely be summed without a documented reconciliation rule. |
| `fact_game_team` | One team per game: `game_id`, `team_key`, `opponent_team_key`, `season_key`, `date_key` (local game date), nullable `arena_key`, `home_away`, `points`, `opponent_points`, `rest_days`, `back_to_back`, `games_in_4_days`, `games_in_6_days`, `travel_miles`, `timezone_shift_hours`, `pregame_opponent_strength`. Windows include current game; null means unavailable. Travel is straight-line previous-venue distance, not observed trip distance. Signed zone shift and opponent metric require explicit implementation definitions. |

`vw_player_value_rank` ranks available model gaps descending within a season; positive gap is predicted minus actual salary share. `vw_team_game_results` provides score margin and win flag. Contract-type filtering is not yet implemented because multiple contract snapshots could duplicate player rows. Views are proposed and untested against MySQL.

## Phase 4 fatigue input contract

The prototype takes one row per team-game with `game_id`, `season`, `margin` (team points minus opponent points), `home`, `back_to_back`, `three_in_four`, `four_in_six` (binary indicators), `travel_1000_miles` (straight-line miles divided by 1,000), `timezone_abs_hours` (absolute change in date-aware venue UTC offset), `altitude_1000_m` (venue elevation in kilometers), and `pregame_opponent_strength` (unit and construction to be defined using only prior games). It drops rows with missing fields and reports their count. These are proposed features, not verified source columns; see [Phase 4](phase4_models.md).

## Actual ARC Power BI tables — 2026-12-09

The real, source-reconciled ARC-only tables and field types are documented in [data/powerbi/README.md](../data/powerbi/README.md). These use a season label such as `2018-19` and a start-year sort column; the proposed prototype inputs above use an end-year convention. Do not join those conventions without an explicit conversion. The proposed salary and game contracts remain unverified.
