# Phase 3 — exploratory analysis prototype

**Status:** Synthetic workflow tested; actual NBA EDA is blocked by unverified real-data coverage, source rights, missing source adapters, and missing validated game, venue and payroll inputs. There are **no real findings, case studies, fatigue comparisons or payroll efficiency results** in this phase. See [source validation](data_sources.md#phase-1-validation-update--2026-12-07) and [Phase 2](phase2_cleaning.md).

## Questions this prototype can explore after blockers are resolved

For each season, count player-season rows and non-missing salaries, summarize minutes, age, documented performance and salary share with minimum, median and maximum, and report contract-type coverage and missing positions. Inspect salary/performance scatterplots by season and contract type, and investigate outliers and small samples. A median is a middle observation; it does not tell us why a pattern occurs. The season counts alone do not establish coverage of every eligible player.

This prototype is player-season only. Game schedules, arena data, travel/rest features, team payroll, opponent quality, trade stints, validated contract classification, and independent source aggregate reconciliation remain future prerequisites. No statistical model or backtest is included. Results from the invented fixture cannot answer any NBA question.

## How to run

From the repository root, using the existing labeled synthetic fixture:

```bash
python3 src/eda.py --sample \
  --input data/sample/example_output/player_season.csv \
  --quality data/sample/example_output/quality_report.json \
  --output data/sample/eda_another_run
python3 -m unittest discover -s tests -v
```

Choose an output directory that does not already exist; the command refuses to overwrite it. Both input and output must be under `data/sample/` in sample mode. For a later permissible real-data run, use validated standardized outputs outside `data/sample/` and omit `--sample`. The report checks row counts and missing keys against the paired quality report, but it cannot prove that the report belongs to that exact CSV, that player identities are correct, or that sources are complete. Track provenance and hashes independently.

[03_eda.ipynb](../notebooks/03_eda.ipynb) provides a beginner-readable synthetic walkthrough and a labeled scatterplot. Run it from the project root in a Jupyter environment; its optional plot dependency is listed in `requirements-eda.txt`. The notebook is currently hardcoded to sample data so it cannot accidentally be presented as real output. The preceding understanding and cleaning notebooks have not yet been created.

## Verification log — 2026-12-07

| Check | Result |
|---|---|
| `python3 -m unittest discover -s tests -v` | Passed: 8 tests total, including 3 EDA checks for missing salaries, duplicate keys and mismatched report counts. |
| Synthetic EDA CLI | Passed; output is in `data/sample/eda_example/` and is labeled synthetic. |
| Notebook code cells | Executed sequentially as Python with Matplotlib's non-interactive Agg backend. Plot construction succeeded; no graphical display was inspected. This was not a Jupyter kernel execution. |
| Jupyter notebook execution | Not tested: `jupyter` command and `nbformat`/`nbclient` modules unavailable in the active environment. Notebook execution order across the planned project is not verified. |
| Actual NBA EDA, season completeness, data rights, source totals and joins | Blocked or not tested; no validated real files or usable established all-in-one metric. |
| Game, travel, altitude, fatigue and payroll EDA | Blocked: required real inputs and definitions are not validated. |
| Phase 4 models and backtest | Not started; awaiting user approval. |
