# NBA Front Office Decision Hub — project brief

**Current status (2026-12-07):** Real source files have since been acquired and audited; the phase notes below are dated historical entries. Salary data for 2024–25 and 2025–26, source-use rights, certified identities, venue metadata and a time-safe player metric remain unresolved. For the latest evidence and provider inquiry, see [the blocker follow-up](blocker_followup_2026-12-07.md). No real NBA model findings or validated Power BI file have been produced.

**Status:** Phase 1 draft, 2026-12-07. Source feasibility and publication rights remain to be verified; no data has been downloaded or analyzed.  
**Audience:** NBA general manager, assistant GM, analytics staff, and a recruiter.  
**Decision:** identify potentially cost-effective players for further scouting and understand the relationship between schedule stress, spending, and results.

## Questions and scope

The six questions below preserve the original brief while specifying how we will make them measurable:

1. **Contract value:** Which players provide the most and least on-court value relative to their salary as a share of that season's cap, accounting for performance, age, position, minutes and contract context? Estimate a *salary gap* in percentage points of cap: predicted salary share minus actual salary share. A positive gap means the model predicts a higher salary than observed; it is not a direct estimate of wins or a true market appraisal.
2. **Contract distortions:** How do rookie-scale, maximum, and veteran-minimum contracts affect comparisons? Display these groups separately, with unknown classifications visible. Do not infer contract type from salary alone without a documented, validated rule.
3. **Fatigue:** How are back-to-backs, 3-in-4 and 4-in-6 schedules, estimated travel, time-zone shifts and altitude associated with a team's win probability and point margin after accounting for opponent strength and home court?
4. **Team efficiency:** How do team payroll and wins compare across seasons? Show win percentage and clearly defined season-matched payroll as a share of cap, and benchmark spending against wins; payroll snapshots are not necessarily final cap accounting.
5. **Trade board:** For a documented team situation, identify five potential targets using observable value, role, availability, contract and budget criteria, with uncertainty and explicit feasibility checks. This is a screening tool, not proof that a trade is possible.
6. **Backtest:** Do season-N underpaid labels predict better-than-expected season-N+1 value versus a naive comparator, using only information available at the decision date? Report sample counts, hit rates, uncertainty and weak or negative results.

**Proposed population:** NBA regular-season players and team games for eight completed seasons, 2018-19 through 2025-26 inclusive, subject to real coverage and permissible use. 2026-27 is in progress and excluded. COVID disruptions and neutral-site games must be flagged. Seasons with fewer scheduled games require win percentage or appropriately normalized quantities.

**Grains:** player × season for performance and value; team × game for fatigue; team × season for payroll efficiency; player × contract × season (and team when supported) for salary. Track source IDs and transaction stints; a traded player's season total must appear once for player-value analysis, without repeating total salary per team. Define salary and payroll timing explicitly after inspecting source data.

## Approach

- **Data:** evaluate the candidates in [data_sources.md](data_sources.md); inspect actual files and usage rights before selection. Arena coordinates, elevation and IANA time-zone identifiers need a documented, season-aware reference; previous game venue is not proof of actual travel itinerary.
- **Value metric:** VORP is the preferred established measure if a source permits the planned analysis and publication. It converts box-score-based BPM into estimated total contribution above a replacement player and reflects playing time. It misses off-ball impact and other tracking information and is not a direct measure of trade value. Source rights and eight-season coverage are unresolved; assess a permitted established alternative before choosing, without presenting a proxy as VORP.
- **Baseline:** ordinary least squares predicting salary share from the chosen metric, age, position and minutes; choose and justify a minimum-minutes threshold before examining results, show excluded players, and assess sensitivity. Calculate gaps with out-of-time predictions. Contract categories will be stratified or included as appropriate after checking sample sizes and overlap.
- **Fatigue:** logistic regression for win and linear regression for margin. Use pregame opponent strength estimated only from prior games, home/away, season and schedule features. Define windows using local game dates, include the current game, and calculate consecutive days/rest consistently. Present effect sizes, confidence intervals and sample sizes; handle repeated teams/games with an appropriate dependence-aware uncertainty method. Associations are not causal effects.
- **Backtest:** for each N, train the salary model using seasons strictly before N, generate season-N gaps from N's completed season, rank within season/eligible contract group, then evaluate only N+1 outcomes after N+1 ends. Set the hit definition and naive comparator before evaluation. Report player attrition separately; do not count absent N+1 players as successes or quietly drop them. This is a retrospective end-of-season decision, not a prediction made at the start of N.
- **Warehouse and reporting:** MySQL star schema with player-season, game-team and contract facts plus player, team, season, date and arena dimensions. Validate row counts, keys and joins after loading. Design Power BI pages and DAX; a .pbix will be claimed only if actually built and checked.

## Data quality and decisions

Check source coverage and types; duplicate player-season and team-game keys; player IDs and name mismatches; missing and non-comparable salaries; trades and team changes; team/payroll aggregation and join counts. Preserve source files, document exceptions, and never silently fill missing salary with a minimum. Record exclusions, eligibility and reconciliation totals by season. Use small synthetic data only for tests in `data/sample/`, never for findings.

## Deliverables and phase checklist

- [x] Workspace inspected; project brief and source inventory drafted.
- [ ] Phase 1 source validation: obtain eligible files, verify eight-season coverage, fields, joins, terms and publication constraints; compile and verify arena references. No source data downloaded yet.
- [ ] Phase 2: cleaning, dictionary, reproducible pipeline, MySQL schema and validation.
- [ ] Phase 3: exploratory analysis and data-quality report.
- [ ] Phase 4: baseline models, fatigue analysis, time-aware backtest and sensitivity checks.
- [ ] Phase 5: Power BI model, measures, layouts and build guide.
- [ ] Phase 6: sourced headline, three real case studies, decision memo, README, walkthrough and 12 evidence-based interview answers.
- [ ] Verification: run code and notebooks in order, validate aggregates and SQL, review secrets, and report passed, failed and unavailable checks.

**Pause:** obtain Yev's OK after each phase. Phase 1 is proposed, not data-validated. No modeling begins before approval to move on.

## Limits and success

An observational dataset cannot establish the causal effect of travel or salary. Salary estimates, role, injuries, availability, actual flights, tax/apron constraints, and trade assets can be missing. A successful project has traceable, reproducible results, honest backtesting, defensible licensing and a GM-facing recommendation whose caveats are explicit; there are no findings yet.

## Phase 1 validation update — 2026-12-07

The publisher lists schedule, team-box and player-box files for each season ending 2019–2026. These are file listings, not verified contents. Salary coverage is publisher-claimed, and public-portfolio/modeling rights and a suitable established all-in-one metric remain unresolved. A local salary-file request failed on DNS; no data files were downloaded. See [the validation log and manual paths](data_sources.md#phase-1-validation-update--2026-12-07). Phase 1 is therefore not fully validated, and Phase 2 has not started.

## Phase 2 prototype — 2026-12-07

Cleaning code, synthetic fixtures, a proposed MySQL schema/views/checks, a data dictionary and a cleaning guide have been added. Real source adapters, source rights, row-level coverage and an actual MySQL load remain unverified. The phase is a prototype, not an end-to-end completion; see [the cleaning guide](phase2_cleaning.md). Phase 3 remains paused for Yev's OK.

## Phase 3 prototype — 2026-12-07

A descriptive player-season EDA script and synthetic notebook walkthrough are available; no real NBA analysis has been performed. Source coverage, rights, player-metric choice, real-data adapters, and game/venue/payroll inputs remain blockers. See [Phase 3 status and verification](phase3_eda.md). Phase 4 is paused pending Yev's OK.

## Phase 4 prototype — 2026-12-07

Time-aware OLS salary gaps, an N+1 backtest and preliminary fatigue regressions have synthetic tests only. Real NBA models remain blocked by unverified source rights, coverage, identities, metric, and schedule/venue inputs; fatigue uncertainty needs further work for repeated-team dependence. See [Phase 4 methods and verification](phase4_models.md). Phase 5 is paused pending Yev's OK.

## Phase 5 specification — 2026-12-07

A Power BI reporting model, proposed DAX measures, five-page layout and build/validation guide have been drafted in `dashboard/`. No reporting extracts or `.pbix` exist and no DAX has been executed. Real source rights, coverage, source adapters, actual model outputs and fatigue uncertainty remain blockers. Phase 6 is paused pending Yev's OK.

## Phase 6 portfolio documentation — 2026-12-07

A README, methodology, limitations, GM memo, walkthrough and interview preparation have been drafted. These describe the prototype and blockers; no real headline, three real case studies, validated backtest or trade targets exist. Overall project completion remains blocked by source rights, validated real data and metric, model validation, MySQL and Power BI execution.
