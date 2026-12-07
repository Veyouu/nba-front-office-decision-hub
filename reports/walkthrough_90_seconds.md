# 90-second walkthrough — current prototype

*This script describes the current state, not a finished NBA analysis. Allow about 90 seconds at a conversational pace.*

> I built the NBA Front Office Decision Hub to explore a practical roster question: which players might deliver useful on-court value for their cap cost, and which apparent bargains are explained by contract rules?
>
> The project is currently a prototype. I identified candidate salary and game datasets, but I haven't verified their row-level coverage or the rights needed for the planned modeling and public portfolio. I also haven't selected an established player-value metric with confirmed coverage and permission. So there are no NBA findings or trade recommendations yet.
>
> The cleaning code expects one reconciled player-season row. It stops on duplicate keys, preserves missing salaries, and reports unmatched records. That matters when a player changes teams: joining season totals to several stints can multiply a salary or performance value.
>
> For the baseline, I predict salary as a share of that season's cap using performance, age, position and minutes. The difference between the expected and observed salary is a screening gap, not proof of market value. The backtest trains on earlier seasons, selects players after season N, and checks the next season against a simple comparator. It also reports missing outcomes.
>
> The fatigue prototype estimates associations with wins and point margin using schedule and opponent features. Its uncertainty still needs work for repeated teams. The SQL model and Power BI pages are specifications; they haven't been run in their target applications.
>
> My next step is to secure usable data, validate joins and source totals, and run the backtest on real seasons. Only then would I recommend a shortlist, with contract context, uncertainty and trade feasibility checked separately.
