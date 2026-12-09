# Part 1 follow-up: MySQL and schedule checks

**Status:** Partial. This increment reduces technical and schedule-filtering gaps, but it does not clear the original salary, source-rights, identity, travel or prediction-time blockers. All data used for the source-backed SQL results is the existing real LUMA ARC extract; synthetic SQL fixtures below are only tests.

## MySQL: real ARC descriptive layer

On 2026-12-09, the free [MySQL Community Server 8.4.11](https://dev.mysql.com/downloads/mysql/8.4.html) macOS ARM archive was downloaded from Oracle's CDN to a temporary directory. Its MD5 `6e89113f04f2af85d0a164573493db3a` matched the official download listing. An isolated server was started with network access disabled and a private local socket; it was shut down after testing. It is not a permanent installation or a running database. The initial sandboxed initialization failed with `SIGSEGV (Invalid permissions for mapped object)`; a fresh temporary initialization outside that restriction succeeded.

The original `sql/schema.sql`, `sql/views.sql`, and `sql/validation.sql` executed successfully in MySQL 8.4.11. Synthetic test-only player and paired team-game rows exercised the two views and integrity queries; the views returned the expected synthetic rank and opposite signed margins, and the validation queries returned no violations. This is not a real-data test of the original salary/game star schema, which still lacks its required inputs.

Added `sql/arc_descriptive.sql`: a separate three-table star schema with player and season dimensions, one player-season fact, unique and foreign keys, and descriptive coverage and qualified-leader views. Loaded the real ARC data via `src/load_arc_mysql.py`, then compared every row and column back to independently validated CSVs with `src/validate_arc_mysql.py`: 864 players, 8 seasons and 3,179 fact rows matched. `sql/arc_validation.sql` returned the expected counts and no duplicate, orphan or invalid rows; foreign-key checks were enabled. MySQL rejected duplicate player ID (error 1062), nonexistent player foreign key (1452), and negative games (3819); a repeated load failed on the duplicate key and left all rows unchanged. The view's eight qualified first-ranked players were also compared with the existing source-backed report. Tests do not establish that ARC is a salary-value metric or a time-safe backtest input.

### Reproduce in an existing MySQL installation

Run only in an explicitly selected **new empty database**, with the frozen raw LUMA source and all three `data/powerbi` CSVs present. Configure authentication using the MySQL client's usual secure configuration; do not commit passwords. Substitute your own database and local socket paths. The scripts accept `--mysql` if the client is not on PATH.

```bash
mysql --socket=/path/to/mysql.sock arc_example < sql/arc_descriptive.sql
python3 src/load_arc_mysql.py --socket /path/to/mysql.sock --database arc_example
python3 src/validate_arc_mysql.py --socket /path/to/mysql.sock --database arc_example
mysql --socket=/path/to/mysql.sock arc_example < sql/arc_validation.sql
```

The loader first reconciles CSVs against the frozen raw source, then inserts in one transaction. It does not delete or replace existing rows; rerunning into populated tables is rejected by primary keys. The schema uses `CREATE TABLE` without destructive reset statements. Names are encoded as UTF-8 hex literals, and numeric values are validated before SQL is sent to the client.

## Regular-season schedule review

`src/review_regular_season.py` removes the three specifically documented Cup finals (2023–24 through 2025–26) from the existing ESPN-derived schedule review extract. The [NBA confirms](https://www.nba.com/pacers/news/pacers-learn-group-draw-for-2025-nba-cup) the championship game does not count in regular-season standings. The local output under `data/processed/venue/regular_season_review.csv` is git-ignored and **review only**; the script preserves raw source values and does not claim the remaining games or venues are certified.

From 9,522 source-labelled completed NBA-team games, it excluded exactly three championship IDs, leaving 9,519. Counts by season-end year are 2019: 1,230; 2020: 1,059; 2021: 1,080; and 2022–2026: 1,230 each. These counts show the effect of the explicit filter, not independent proof of every game's completeness or venue. The script rejects duplicate IDs, a missing final, and a final in an unexpected season. See the generated local JSON summary for counts.

Other free source leads do not resolve rights or coverage: the [NBA player game logs dataset](https://huggingface.co/datasets/cbratkovics/nba-game-logs) covers 2021–22 onward and specifically notes seven missing games in 2024–25. Its publisher says its upstream NBA-derived content retains underlying terms, despite a CC0 packaging label. It can inform further coverage investigation, but it is not proof that the full eight-season game database is cleared or complete. No new salary dataset with confirmed eight-season coverage and suitable downstream terms was established. A check on 2026-12-09 of the authorized Stats Perform inquiry thread found only the sent request and no reply. That request explicitly sought information without agreeing to a purchase or contract.

## Remaining gates

- **Salary:** missing the last two workbook seasons; consistent salary basis, underlying rights and completeness remain unverified. No salary modeling or team payroll ranking is justified.
- **Identity:** existing exact-name and alias matches remain review candidates; no salary-player joins are certified.
- **Games and arenas:** upstream schedule rights, seven contradicted venue records, neutral-site differences, historical physical venue and geographic metadata remain open. A final-game exclusion alone does not validate fatigue features.
- **Prediction:** the ARC archive is retrospective, with no verified historical release-as-of dates. No out-of-sample NBA backtest is claimed.
- **Database:** the real ARC-only star schema was tested; the broader value, contracts and team-game schema still needs real source loads and reconciliation. Power BI Desktop rendering and Part 2 remain untested and unstarted.

Verification: `python3 -m unittest discover -s tests -q` passed 22 tests. Source-dependent ARC integration tests require the ignored raw source; the three Cup-filter tests use labeled synthetic inputs. No purchases or subscriptions were made.
