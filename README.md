# NBA Front Office Decision Hub

**Status: partially validated; the requested decision hub remains incomplete.** The project explores roster value, payroll efficiency and schedule stress using Python, MySQL and Power BI. A separate [retrospective ARC v2 descriptive report](reports/luma_arc_v2_retrospective.md) now uses real, CC BY 4.0-licensed LUMA ratings for eight seasons. Salary-model, fatigue and backtest prototypes have been exercised on **synthetic test data only**; their real-data coverage and usage rights remain unresolved. There is no validated salary-value finding, player trade recommendation or `.pbix`. A seven-page PBIP prototype has been generated and schema-checked, but its semantic model and rendering have not been tested in Desktop. The latest [free-data and identity review](docs/free_data_gap_review_2026-12-09.md) identifies remaining permission, coverage and venue gaps.

## The decision

A front office needs a defensible way to screen potential player targets while distinguishing on-court performance, salary-cap cost and contract restrictions. The intended output is a five-player trade target board supported by a transparent analysis and a short GM memo. A shortlist is a starting point for scouting and cap review, not proof that a trade is legal or achievable.

## Six questions

1. Which players provide more or less on-court value relative to salary as a share of the season's cap, accounting for age, position, minutes and contract context?
2. How do rookie-scale, maximum and veteran-minimum contracts distort salary comparisons?
3. How are schedule congestion, travel distance, time-zone shifts and altitude associated with team outcomes, after accounting for home court and opponent strength?
4. Which teams turn payroll into wins most or least efficiently?
5. Given an explicit team situation and budget, which five players merit further trade investigation?
6. Do underpaid labels from season N predict better-than-expected value in N+1 relative to a naive baseline?

## What exists and what does not

| Component | Current evidence | Status |
|---|---|---|
| Sources | Local ARC v2, six-season salary workbook, and eight-season schedule files | Salary and schedule reuse rights, completeness, salary definition and 2024–26 salary coverage unresolved; [source inventory](docs/data_sources.md). |
| Cleaning | Standardized player-season join, duplicate checks and missing-salary report | Tested on synthetic fixtures; no real-source adapters or real joins. |
| SQL | Original proposed schema and separate ARC descriptive schema | Both execute in temporary MySQL 8.4; real ARC data reconciles row by row. The wider salary/game schema has only synthetic fixture checks. |
| EDA | Descriptive script, one illustrated notebook, and an ARC v2 retrospective report | ARC report uses real LUMA ratings; the notebook remains synthetic and ran in a Jupyter kernel during the Phase 0 audit. |
| Models | Time-aware salary baseline, N+1 backtest and preliminary fatigue regression | Synthetic tests only; no real NBA fit or backtest. Fatigue uncertainty needs repeated-team dependence assessment. |
| Power BI | [Saved ARC web explorer](https://app.powerbi.com/groups/1857ab45-3a5c-4a0a-b575-38062cdef7cf/reports/5b039219-04e3-4fb6-8397-9a4f170e5a5b/205b98d9dff950a75e47?experience=power-bi), [ARC tables](data/powerbi/README.md), and [PBIP prototype](dashboard/PROJECT_README.md) | Web explorer is descriptive only. PBIP report files pass schema checks, but TMDL, refresh, DAX and Desktop rendering are untested; decision pages remain blocked. |
| GM memo | [Decision memo](reports/decision_memo.md) | Three real retrospective ARC examples; trade targets and salary findings remain unavailable. |

**Salary-value headline:** Not available. The real ARC-only report documents descriptive historical impact rankings, not contract value. The three requested decision case studies must come from verified real outputs, not from synthetic fixtures. No backtest success is claimed.

## Method in plain language

The salary baseline predicts salary share from a player's measured performance, age, position and minutes, using earlier seasons for training. A positive gap means the model expected a higher salary share than observed; that gap is a screening signal, not a direct measurement of wins or true trade value. Contract groups must be examined separately. The minutes threshold is provisional and must be sensitivity-tested.

The proposed backtest selects season-N positive-gap players and assesses the next season using a salary model fitted through N. The primary hit is a positive realized N+1 salary gap, compared with all eligible N candidates with observable N+1 outcomes. Long contracts may make a gap persist mechanically, and missing future outcomes can bias comparisons. Report denominators, attrition and weak results, and add dependence-aware uncertainty before making a decision claim. [Full methodology](docs/methodology.md).

The fatigue prototype estimates associations with point margin and win odds using schedule and opponent features prepared before tipoff. It uses game-clustered intervals but does not yet account for repeated-team dependence. Travel is estimated straight-line venue distance, not actual travel. These estimates cannot establish causation. [Limitations and next steps](docs/limitations.md).

## Source and usage status

The planned sample is eight completed seasons, 2018-19 through 2025-26. SportsDataverse lists schedule and box-score files for the corresponding season-ending years, and the candidate salary dataset claims historical coverage. Neither fact proves row-level completeness. The salary dataset's terms and upstream ESPN/NBA rights do not yet establish permission for the intended public portfolio and model use. ARC v2 provides eight-season retrospective impact estimates under CC BY 4.0, but its point-in-time suitability and complete player coverage are unverified. See [source inventory and manual download instructions](docs/data_sources.md#phase-1-validation-update--2026-12-07).

## Setup and synthetic demonstration

Run commands from the repository root. Use a Python environment compatible with the dependencies; Python 3.14.4 and NumPy 2.4.4 were available for the synthetic tests in this session. `requirements.txt` documents the standard-library cleaning prototype; `requirements-models.txt` pins NumPy for model tests. `requirements-eda.txt` is optional for the notebook plot.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-models.txt
python -m unittest discover -s tests -v
python src/models/value_backtest.py --sample \
  --input data/sample/model_players.csv \
  --output data/sample/my_model_test
```

The sample command requires a **new** output directory; pick a different name on a repeat run. Everything under `data/sample/` is invented for code tests and cannot support an NBA finding. Real data requires rights clearance, source-specific adapters, reconciled identifiers, independent validation and an established metric before use. Raw and processed source data and `.env` are ignored by Git; that is not a substitute for a full rights or secret review.

## Repository guide

- `src/clean.py`, `src/eda.py`, `src/models/`: prototypes and their input contracts.
- `data/sample/`: explicitly labeled synthetic fixtures and synthetic example outputs.
- `data/powerbi/`: three attributed, validated real ARC-only tables; not a salary or fatigue model.
- `sql/`: proposed MySQL schema, views and validation queries.
- `notebooks/03_eda.ipynb`: synthetic visual walkthrough; the other planned notebooks are not yet present.
- `dashboard/`: Power BI design, proposed DAX and build instructions.
- `docs/`: brief, sources, dictionary, methodology, limits and phase records.
- `reports/`: current GM memo, short walkthrough and interview preparation.
- `tests/`: synthetic prototype tests plus source-dependent ARC reconciliation and tampering checks.

## Verification and next steps

See [verification log](docs/verification_log.md) and [latest blocker follow-up](docs/blocker_followup_2026-12-07.md) for checks and gaps. Next, obtain free sources and permissions where possible; verify salary, contracts, IDs, game venues and joins; secure a time-safe player metric; load/test MySQL; run real salary and chronological analyses; then build and validate the Power BI report. The salary headline, three case studies, target board and recommendation remain blocked until those steps yield defensible evidence. No purchase or subscription is authorized.

## Sourcing update — 2026-12-07

Since the earlier prototype status, real LUMA ARC v2 and Hoop Impact Bench data have been acquired under `data/raw/luma/`. ARC's publisher checksum matches, and one-year rating rows exist for all eight proposed seasons; historical point-in-time validity and player completeness remain unverified. The game file contains seven of the eight target seasons, not eight. Salary data, rights clearance where applicable, source adapters and real-model validation remain blocked. See the [latest acquisition log](docs/data_sources.md#real-data-acquisition-update--2026-12-07); earlier statements that no source files were present are superseded. No salary-value, fatigue, or backtest findings have been produced.

## Subsequent source audit — 2026-12-07

The salary workbook supplied by Yev contains six of the eight target seasons, with 2024-25 and 2025-26 absent. A partial SportsDataverse schedule extract supplies 2018-19 game rows, completing eight seasons **across two sources**, but identities, venues and usage rights are not fully validated. See the [source audit](docs/source_audit_2026-12-07.md). There are still no real value or fatigue findings. Earlier statements that no salary workbook or 2018-19 game records had been acquired are superseded.

## Free-data update — 2026-12-07

The [LUMA ARC v2 retrospective](reports/luma_arc_v2_retrospective.md) reports actual source-backed player-impact rankings for all eight seasons with attribution. A [Power BI import guide](dashboard/luma_arc_powerbi.md) and actual data extract are available; no `.pbix` or DAX has been tested. This supersedes earlier statements that no real NBA descriptive results exist. The source does not supply salaries or complete minutes, or validate a point-in-time backtest. No purchases or subscriptions were made; the salary, venue and rights blockers remain.

## ARC export verification — 2026-12-09

`python3 src/validate_arc_tables.py` checks each ARC fact record against the frozen source and verifies both dimensions. It reconciles 3,179 player-season records, 864 players, eight seasons and 2,991 publisher-qualified rows. The [table guide](data/powerbi/README.md) records attribution, keys, types, limitations and rebuild instructions. These descriptive tables do not resolve the salary or schedule blockers; they do not automatically update the existing web model.

## MySQL and schedule follow-up — 2026-12-09

A temporary MySQL Community server verified an ARC-only star schema using real records; the broader salary/game model remains unpopulated. A local review filter excludes NBA Cup finals from regular-season schedule counts. See [the follow-up](docs/part1_followup_2026-12-09.md) for commands, tests and remaining rights and data gates.

## Identity and venue review — 2026-12-09

A [follow-up](docs/source_identity_venue_followup_2026-12-09.md) documents 22 player-season identity leads, a one-season DunkAPI game sample with stated modeling and publication terms, and historical venue-location candidates. These checks do not certify salary joins or travel venues; full salary and game-source rights and eight-season coverage remain open.

## Power BI handoff — 2026-12-09

Open the [ARC-only web explorer](https://app.powerbi.com/groups/1857ab45-3a5c-4a0a-b575-38062cdef7cf/reports/5b039219-04e3-4fb6-8397-9a4f170e5a5b/205b98d9dff950a75e47?experience=power-bi), or follow [the PBIP prototype instructions](dashboard/PROJECT_README.md) on a Windows machine with Power BI Desktop. The project definition passed PBIR schema validation; it has not been opened or rendered in Desktop. The seven pages are largely status placeholders, and the custom theme is a separate file.
