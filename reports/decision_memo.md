# Decision memo: build a defensible target board

**To:** General manager  
**From:** Analytics  
**Decision date:** To be selected with the team scenario  
**Subject:** Evidence needed before naming five trade targets

## Observation

A real retrospective ARC v2 source covers eight season boards, but it measures estimated impact rather than salary value. Its historical point-in-time availability is not verified. The salary and fatigue workflows remain tested on synthetic data only: the local salary workbook covers six target seasons, and rights and definitions are unresolved. Contract-type classification, comparable team payroll, and validated game-and-arena inputs are not available. See the [ARC descriptive report](luma_arc_v2_retrospective.md) and [data audit](../docs/audit_report.md).

## Interpretation

A positive salary gap could help prioritize scouting if it survives contract-group comparisons and an honest out-of-sample test. Today there is no evidence that the gap predicts future value for NBA players. A salary may remain low because of a contract rule or a long-term deal, not because the player will improve. Schedule-stress estimates would also be associations, with travel approximated from venues and repeated-team uncertainty still needing work.

## Recommendation

Do not name trade targets from the current prototype. First, obtain data and permissions appropriate for the intended use; validate season coverage, player IDs, salary and contract definitions, game venues and the chosen performance metric. Then run the prespecified chronological backtest, publish the naive comparison and missing-outcome counts, and review sensitivity by contract type. If the evidence supports screening, specify the team's role, decision date and budget and present up to five eligible candidates for scouting and cap review. This is the next decision we can responsibly act on now.

## Limitation

No player or team recommendation, headline result, causal fatigue effect, or expected trade return is supported yet. Even a validated model will not establish trade legality, asset cost, health or player fit. A weak or negative backtest, material selection bias, missing data or an unfavorable rights review would change or stop the recommendation.
