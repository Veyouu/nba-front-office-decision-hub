# Free data gap review — 9 December 2026

The full decision dashboard remains blocked; this review produces identity diagnostics, not salary or fatigue findings. No purchase or subscription was made.

## Salary lead and rights

An indexed [MrBridge salary dataset card](https://huggingface.co/datasets/Mr-Bridge/nba-salary-cap-contracts-2016-2026) describes salary snapshots through 2025–26 and a `player_id` field. It says the player salaries come from HoopsHype, acknowledges that underlying source rights belong to their owners, and describes the dataset as provided for research and educational use. The card says salaries are snapshots rather than final accounting. Its `other` license label does not establish permission for a public portfolio dashboard or redistribution. The meaning and compatibility of the ID field are not verified.

The search index displayed a dataset description, but opening the live dataset page in the browser returned **404** on 9 December 2026. No file was obtained or counted, so eight-season row presence, uniqueness, completeness, salary basis and the missing years cannot be verified. The indexed description is a lead, not proof of an accessible or licensed dataset. No salary data was incorporated into Power BI.

## Identity coverage audit

`src/consolidate_identity_review.py` combines the previously generated six-season workbook review, alias research, cross-season leads and final 22 researched leads without changing the source files. It keeps evidence classes separate and flags competing candidate IDs, duplicate player-season assignments and whether the candidate appears in the same season of the ARC extract. It produces a local, ignored review queue rather than an approved join.

For 2,692 workbook rows, the existing evidence yields one distinct candidate ID for each, with no same-season candidate-ID collisions. Of those candidates, 2,274 occur in the ARC extract in the same season and 418 do not. This is a coverage diagnostic: a unique candidate is not an independently certified identity, and absence from ARC does not imply an incorrect identity. The audit neither verifies salaries or contract/team allocation nor covers the two missing workbook seasons. It cannot establish rights or produce an analysis-ready salary table.

Reproduce with the local ignored input files present, using new output paths:

```sh
python3 src/consolidate_identity_review.py \
  --output data/processed/identity/consolidated_review_2026-12-09.csv \
  --summary data/processed/identity/consolidated_summary_2026-12-09.json
```

The tool refuses to overwrite either output. `python3 -m unittest discover -s tests -q` passed 28 tests, including synthetic checks for competing IDs, collisions, absent leads and duplicate keys. The identity audit itself uses the real existing review queues and ARC extract.

## Venues and game rights

An indexed [MrBridge game dataset description](https://github.com/MrBridgeHQ/mrbridge-datasets/blob/main/nba-home-court-2017-2026/README.md) describes an ESPN-derived 2016–17 through 2025–26 dataset under CC BY-SA 4.0, while also calling it a non-commercial analysis dataset. These statements and ESPN upstream rights need reconciliation for the intended publication; the source is also potentially dependent on the same feed as the existing schedule and is not independent proof of its venue accuracy. The description was not a downloaded or validated eight-season file. It does not supply verified coordinates, time-zone histories or elevation.

The previous review already identified 8,289 unique game-identity candidates across seven overlapping seasons and documented 12 special-site cases, but seven source venue values are contradicted by official NBA evidence; 94 neutral-flag disagreements remain. The 2025–26 DunkAPI comparison and HIFLD venue-name matches are useful leads, not independent certification of every historical venue. See [the detailed review](source_identity_venue_followup_2026-12-09.md) and [outlier evidence](../data/processed/venue/venue_outlier_review.csv). Travel and fatigue modeling remains blocked pending game rights, adjudicated locations and time-aware geographic metadata.

The retrospective ARC data also lacks verified decision-date availability. Even with salary and venue permissions, that prevents claiming a leakage-free historical prediction backtest until an appropriate point-in-time metric is established.
