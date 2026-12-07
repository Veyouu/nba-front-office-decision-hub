-- Values are populated only by a later, time-aware modeling phase.
CREATE VIEW vw_player_value_rank AS
WITH eligible AS (
  SELECT fps.player_key, fps.season_key, p.player_name, fps.minutes,
         fps.performance_metric_name, fps.performance_value,
         fps.expected_salary_share, fps.value_gap, fps.model_version
  FROM fact_player_season AS fps
  JOIN dim_player AS p ON p.player_key = fps.player_key
  WHERE fps.value_gap IS NOT NULL
)
SELECT eligible.*,
       DENSE_RANK() OVER (PARTITION BY season_key ORDER BY value_gap DESC) AS value_rank
FROM eligible;

CREATE VIEW vw_team_game_results AS
SELECT g.game_id, g.team_key, g.opponent_team_key, g.season_key, g.date_key,
       g.arena_key, g.home_away, g.points, g.opponent_points,
       g.points - g.opponent_points AS point_margin,
       CASE WHEN g.points > g.opponent_points THEN 1 ELSE 0 END AS win,
       g.rest_days, g.back_to_back, g.games_in_4_days, g.games_in_6_days,
       g.travel_miles, g.timezone_shift_hours, g.pregame_opponent_strength
FROM fact_game_team AS g;
