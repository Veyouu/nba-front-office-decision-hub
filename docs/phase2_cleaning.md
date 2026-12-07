# Phase 2 — cleaning and SQL framework

**Status:** prototype tested with synthetic fixtures only; no real data, source adapters, real joins or MySQL execution. Source rights and verified eight-season contents remain blocked as described in [data_sources.md](data_sources.md). A live load cannot be built responsibly until source files and schemas are available. This phase is not a verified end-to-end data pipeline.

## Cleaning decisions

- Inputs follow the documented project contract, not publisher schemas. An eventual source adapter must document column mappings, source version, metric, salary basis, time frame and ID reconciliation. The synthetic `performance` value is not a real metric.
- Player-season performance and salary keys must be unique. Duplicate keys stop the run, so traded-player stints must be reconciled into one season total by a separately documented source-specific step; salaries cannot be repeated across teams.
- The stats table drives a left join; absent or blank salaries stay blank and are listed. Salary-only keys are reported for investigation. Identity matching is exact; no fuzzy name matches or guesses are made. Counts report join cardinality; they do not prove the IDs are correct.
- Missing contract types become `unknown`; salary alone does not establish type. Numeric ranges are checked without dropping outliers. Additional source-specific checks, cap consistency within season, type validation and venue checks are needed before real use.
- Sample data is isolated under `data/sample/`; the CLI refuses mixing sample and non-sample paths and refuses to overwrite an existing output directory. Paths are resolved before checking sample containment.

## Run the synthetic example

From the project root:

```bash
python3 src/clean.py --sample --stats data/sample/stats.csv --salaries data/sample/salaries.csv --output data/sample/example_output
python3 -m unittest discover -s tests -v
```

The first command creates a **new** sample output folder and writes a joined CSV and a JSON quality report. If that folder already exists, choose another new folder instead of overwriting it. The report's counts describe invented fixtures only and are not NBA findings.

## SQL use and validation

The files target MySQL 8.0.16 or later, but have **not** been run against MySQL. After reviewing source rights and schema, choose an empty database explicitly and run `schema.sql`, `views.sql`, then load validated source data and run `validation.sql` after each load. Record expected source counts and reconciliation totals alongside query results; zero returned exception rows alone cannot prove complete coverage. MySQL must have foreign key checks enabled. No loader or database credentials are provided yet. Compare season totals to independently sourced game, wins and salary aggregates once those sources are available.

The schema deliberately does not equate a salary snapshot to a final team payroll. Add source-specific allocation and reporting structures only after trade, snapshot and payroll accounting rules can be tested. Validate non-overlapping arena validity periods, arena membership on game date, game date/calendar consistency, and other rules not enforced in the preliminary SQL. Do not expose these unvalidated tables as a completed Power BI model.

## Verification log — 2026-12-07

| Check | Result |
|---|---|
| `python3 -m unittest discover -s tests -v` | Passed: 5 synthetic tests, including duplicate trade stints, missing/unmatched salaries, zero cap, sample separation and existing-output protection. |
| Synthetic command shown above | Passed once; `data/sample/example_output/` contains the generated fixture results. It reported 3 stats rows, 1 nonblank matched salary, 2 missing salary keys and 1 salary-only key. These are not NBA data. |
| `python3 -m compileall -q src tests` | Passed. |
| `git check-ignore` for representative raw/processed files and `.env` | Passed; these paths are ignored. |
| Basic pattern search for credentials in project files | No matching obvious secret patterns; this is not a comprehensive secret audit. |
| MySQL schema/views and validation queries | Not run: `mysql`, `mariadb` and `docker` commands unavailable. |
| Actual source mappings, joins, eight-season counts, venue metadata, aggregate reconciliation and data rights | Not tested or resolved; real files are unavailable and rights remain unclear. |
| Real data loader and notebooks | Not created. |

**Before real use:** confirm model/data rights and obtain the actual datasets, verify source fields and coverage, implement source-specific adapters and identity/trade reconciliation, then run the schema, load and validation queries on MySQL. Pause for approval before Phase 3.
