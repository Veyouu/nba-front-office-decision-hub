# Verification log — 2026-12-07

The project remains a prototype. No real NBA source data or source aggregates were available for verification. Test fixture outputs are synthetic and must never be presented as NBA findings.

## Passed

| Check | Evidence and scope |
|---|---|
| Python unit tests | `python3 -m unittest discover -s tests -v`: 14 tests passed using synthetic fixtures. Covers missing salary, duplicate player-season keys, preserving outputs, sample path isolation in the cleaning CLI, EDA checks, temporal selection, missing future outcomes and basic fatigue model behavior. |
| Synthetic cleaning, EDA and value/backtest CLI | The three commands ran sequentially on the designated sample inputs and produced new output folders under `data/sample/phase6_check_*`. Synthetic outputs are labeled as such. The fatigue function ran through unit tests. |
| Python compilation | `python3 -m compileall -q src tests data/sample/model_fixtures.py` passed. |
| Notebook code cells | The code cells of `notebooks/03_eda.ipynb` ran sequentially in a plain Python process with Matplotlib's non-interactive Agg backend; the chart could not be visually inspected in that run. This was not Jupyter execution. |
| Git ignore checks | Representative `data/raw/`, `data/processed/` and `.env` paths were ignored. |
| Basic credential-pattern scan | No obvious matching credential patterns found in project files. This is a limited pattern search, not a comprehensive secrets audit. |
| Git commits | `git status` reported no commits yet; no claim is made about hidden or external files. |

## Failed or unavailable

| Check | Result |
|---|---|
| Dataset transfer | The earlier local Hugging Face request failed DNS resolution; see [source log](data_sources.md#phase-1-validation-update--2026-12-07). No source dataset was downloaded. |
| Jupyter execution | The `jupyter` command was unavailable, so the notebook was not run through a Jupyter kernel and the full planned notebook sequence does not exist. |
| MySQL schema, views and validation | `mysql`, `mariadb`, and `docker` were unavailable when checked; SQL has not been executed. |
| Power BI | No `.pbix`, semantic model or actual report exists; DAX, slicers, visuals and refresh were not tested. |
| Rights and actual eight-season coverage | Not established. File listings and dataset descriptions are not equivalent to verified data or permission for public modeling. |
| Source aggregates, joins, actual player identities and contract/payroll labels | Not tested without eligible source files and adapters. |
| Real EDA, NBA models and out-of-sample backtest | Not run. The candidate performance metric and fatigue features remain unverified, and fatigue uncertainty needs repeated-team dependence analysis. |
| Headline, three named cases and five-player trade board | Not available; would require real verified results and a defined scenario. |

## Reproduction requirements and cautions

The phase run used Python 3.14.4 and NumPy 2.4.4 in the existing environment. A fresh environment was not created and package installation was not tested. Sample scripts refuse to overwrite output directories; use a new output path when re-running. The only notebook present is `03_eda.ipynb`; the other planned notebooks remain to be created. Verify SQL, a real source-backed pipeline, real source aggregates, Power BI and full notebook execution before calling the project complete.

## Real-data sourcing update — 2026-12-07

A later sourcing pass acquired real LUMA ARC v2 and Hoop Impact Bench files. The ARC v2 file matches its publisher's SHA-256 manifest and contains one-year rows for all eight target seasons; this verifies row presence, not completeness, availability at the historical decision date, or suitability for the backtest. Game and player files match Git blob hashes and cover seven target seasons, not eight. The salary workbook browser download timed out and salary coverage remains unknown. See [the acquisition update](data_sources.md#real-data-acquisition-update--2026-12-07). Earlier statements on this page that no source dataset had been downloaded were accurate at the time but are now superseded. No real NBA models or analytical findings were produced in this sourcing pass.

Hoop Impact Bench's real `hib_minutes.csv` was subsequently acquired as well. Its Git blob hash matches the publisher, it has seven season labels and no duplicate season/game/team/player keys; source completeness, use rights and joins remain unverified. See the acquisition log.

## Salary and 2018-19 game audit — 2026-12-07

The user-supplied salary workbook was read without modification using openpyxl 3.1.5. Six target-season sheets, preliminary normalized-name match counts and the workbook checksum were checked. A partial SportsDataverse schedule extract contains 1,230 distinct 2018-19 NBA-team regular-season games after two All-Star rows are excluded in the audit; each of 30 teams appears 82 times. The published game-source rights, salary basis and permissions, final two salary seasons, source joins, venue coverage and model timing remain unresolved. Run `src/audit_real_sources.py` to reproduce the checks; see [the audit](source_audit_2026-12-07.md). No real-value, backtest or fatigue findings were produced.
# Free-data retrospective update — 2026-12-07

- Prepared the ARC-only Power BI import using `src/export_luma_powerbi.py`; independently checked 3,179 unique player-season rows, eight seasons and 2,991 qualified rows. Extract SHA-256 `8d772ee52f559d54dfb5e5c89a4cab6fd9749339485abd36b0e0a01f1f13b67b`. No Power BI application, `.pbix` or DAX execution was verified. All `min` and `mpg` values in the corresponding source rows are blank and were not imputed.
- Generated `reports/luma_arc_v2_retrospective.md` from the real frozen LUMA ARC v2 CSV, whose SHA-256 matches the recorded manifest. The script checked unique one-season player IDs, eight requested seasons, one qualified rank-1 row per season and rank-1 value against the qualified maximum. A separate calculation independently reproduced the season counts and leaders across 3,179 rows.
- Existing test suite: 14 tests passed. These tests use synthetic fixtures where indicated and are not sources of NBA findings.
- The retrospective board uses the publisher's unverified qualification field and a later model; it is not a salary, payroll, fatigue or point-in-time backtest result. No purchase or subscription was made. Rights and source availability for the requested salary and game analyses remain unresolved.

