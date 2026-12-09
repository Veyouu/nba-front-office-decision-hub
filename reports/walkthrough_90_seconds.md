# 90-second walkthrough

This project asks how an NBA front office might compare player impact with salary, evaluate schedule stress, and test whether a value signal holds up in a later season.

The real data available today is a retrospective LUMA ARC v2 snapshot. I filtered the one-year boards to eight seasons and built three Power BI tables: a player dimension, a season dimension, and a player-season fact table. They contain 3,179 records, covering 864 players. An independent script compares every exported record back to the source. The publisher marks 2,991 records as qualified.

In Power BI, the ARC player explorer shows the season, player, team label, games and impact estimate. For example, the publisher ranks Nikola Jokić first on its qualified 2021–22 board, at 12.56 estimated impact per 100 possessions. This is a model estimate, not a salary-value finding or trade recommendation.

I also built and tested a MySQL version of the ARC tables. The broader salary and fatigue models are prototypes tested with clearly labeled synthetic data. They have not produced real NBA results: two salary seasons and source permissions remain unresolved, player matches need approval, and historic venue and travel inputs need validation.

My next step is to clear those sources and then use a chronological holdout, a simple baseline, and transparent missing-data counts before recommending any targets.
