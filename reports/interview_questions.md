# Twelve interview questions — answers grounded in the current prototype

These answers deliberately describe tested prototype behavior and unresolved work. They do not claim NBA findings or a completed dashboard.

1. **What problem are you solving?**  
   I want to help a front office screen players by performance relative to salary-cap cost, recognize contract constraints, examine schedule stress, compare payroll and results, and test whether a value signal persists. The intended output is a scenario-specific trade board, but no real board exists yet.

2. **What have you actually built?**  
   I created a standardized cleaning and join prototype, an EDA script and synthetic walkthrough, time-aware salary and fatigue model prototypes, proposed MySQL scripts, and a Power BI specification. The Python workflow was exercised on invented fixtures. Real-source adapters, a database load and a `.pbix` remain unfinished.

3. **Why express salary as a percentage of the cap?**  
   The cap differs by season, so the ratio puts salaries on a more comparable scale. It doesn't eliminate differences in contract rules or make a salary snapshot equal to a team's final cap accounting.

4. **How do you define value and why is the metric not final?**  
   The salary gap is predicted salary share minus observed salary share. The proposed player performance metric is an established all-in-one measure such as VORP, which estimates contribution above replacement while accounting for playing time. I have not found a source with both the required coverage and cleared rights, so I cannot claim to have used VORP or reported a real value ranking.

5. **How do you prevent leakage?**  
   For a season-N salary gap, the prototype trains on seasons before N. Selection is made after N ends. The N+1 realized outcome is assessed only after that season and uses a model trained through N. A synthetic test changed N+1 salaries and confirmed that the earlier selection and N error stayed the same. Real source timestamps and a final untouched holdout still need validation.

6. **What is your baseline and how do you judge it?**  
   The salary prototype uses ordinary least squares and compares its mean absolute error with the average salary share in its training data. The backtest compares the selected players' N+1 hit rate with the rate for all eligible season-N candidates with observable outcomes. There is no real result yet, and the comparison includes the selected group.

7. **Why isn't a positive gap automatically a good trade?**  
   A contract can limit salary by rule, and the model can miss injuries, role, defense or opportunity. The board also needs current roster status, assets, salary matching, apron constraints and scouting. A gap is a lead for investigation, not a trade recommendation by itself.

8. **How do you handle traded players and missing salaries?**  
   The current cleaner rejects duplicate player-season keys rather than silently joining multiple stints to one salary. Someone must reconcile season totals and contract records upstream. A missing salary stays blank and is reported; it is not replaced with a minimum. That logic is tested only on synthetic fixtures.

9. **What does your backtest call a hit, and what can go wrong?**  
   A hit means the realized N+1 salary gap, using a model trained through N, is positive. Because contracts can stay unchanged, the gap can persist without an improvement in play. The prototype records missing next-season outcomes, but currently pools reasons for missingness; I would separate them and check sensitivity before drawing conclusions.

10. **How would you interpret your fatigue model?**  
    It estimates associations between schedule features and point margin or win odds while adjusting for specified covariates. It doesn't prove travel caused an outcome. It clusters errors by game, which handles paired team observations but not repeated-team dependence; that is an outstanding limitation. No real fatigue results exist.

11. **Why use a star schema and what still needs verification?**  
    Separate player-season, contract and team-game facts keep different grains clear, and dimensions support filtering by player, team, date, season and arena. The SQL is only a proposed schema: MySQL execution, loads, foreign keys and reconciliation with real sources have not been tested. Salary snapshots cannot be summed blindly into payroll.

12. **What would change your mind, and what comes next?**  
    A weak or unstable out-of-sample lift, heavy outcome attrition, contract-group differences, or unresolved rights would prevent a strong recommendation. Next I would secure permitted data, validate coverage and joins, choose a licensed metric, run a locked time-aware backtest, validate uncertainty, and only then build a Power BI report and evidence-based case studies.
