-- Execute after each load in the intended database and retain results.
-- Compare each count to the loader's documented source and expected counts.
SELECT 'dim_player' AS table_name, COUNT(*) AS actual_rows FROM dim_player
UNION ALL SELECT 'dim_team', COUNT(*) FROM dim_team
UNION ALL SELECT 'dim_season', COUNT(*) FROM dim_season
UNION ALL SELECT 'dim_date', COUNT(*) FROM dim_date
UNION ALL SELECT 'dim_arena', COUNT(*) FROM dim_arena
UNION ALL SELECT 'fact_player_season', COUNT(*) FROM fact_player_season
UNION ALL SELECT 'fact_contract', COUNT(*) FROM fact_contract
UNION ALL SELECT 'fact_game_team', COUNT(*) FROM fact_game_team;

-- Each result below should have zero rows. Constraints prevent duplicate keys
-- and orphan references when foreign_key_checks is enabled; also test them.
SELECT player_key, season_key, COUNT(*) AS n FROM fact_player_season
GROUP BY player_key, season_key HAVING COUNT(*) > 1;
SELECT game_id, team_key, COUNT(*) AS n FROM fact_game_team
GROUP BY game_id, team_key HAVING COUNT(*) > 1;
SELECT source_record_id, COUNT(*) AS n FROM fact_contract
GROUP BY source_record_id HAVING COUNT(*) > 1;
SELECT fps.player_key, fps.season_key FROM fact_player_season fps
LEFT JOIN dim_player p ON fps.player_key = p.player_key
LEFT JOIN dim_season s ON fps.season_key = s.season_key
WHERE p.player_key IS NULL OR s.season_key IS NULL;
SELECT c.contract_key FROM fact_contract c
LEFT JOIN dim_player p ON c.player_key=p.player_key
LEFT JOIN dim_team t ON c.team_key=t.team_key
LEFT JOIN dim_season s ON c.season_key=s.season_key
LEFT JOIN dim_date d ON c.snapshot_date=d.date_key
WHERE p.player_key IS NULL OR s.season_key IS NULL
   OR (c.team_key IS NOT NULL AND t.team_key IS NULL)
   OR (c.snapshot_date IS NOT NULL AND d.date_key IS NULL);
SELECT g.game_id, g.team_key FROM fact_game_team g
LEFT JOIN dim_team t ON g.team_key=t.team_key
LEFT JOIN dim_team o ON g.opponent_team_key=o.team_key
LEFT JOIN dim_season s ON g.season_key=s.season_key
LEFT JOIN dim_date d ON g.date_key=d.date_key
LEFT JOIN dim_arena a ON g.arena_key=a.arena_key
WHERE t.team_key IS NULL OR o.team_key IS NULL OR s.season_key IS NULL
   OR d.date_key IS NULL OR (g.arena_key IS NOT NULL AND a.arena_key IS NULL);

-- Game pairs must mirror teams, scores, season, date and actual arena.
SELECT g.game_id, g.team_key FROM fact_game_team g
LEFT JOIN fact_game_team o ON o.game_id=g.game_id AND o.team_key=g.opponent_team_key
WHERE o.team_key IS NULL OR o.opponent_team_key <> g.team_key
   OR o.points <> g.opponent_points OR o.opponent_points <> g.points
   OR o.season_key <> g.season_key OR o.date_key <> g.date_key
   OR NOT (o.arena_key <=> g.arena_key);
SELECT game_id, COUNT(*) AS team_rows FROM fact_game_team GROUP BY game_id HAVING COUNT(*) <> 2;
SELECT game_id, team_key FROM fact_game_team WHERE points = opponent_points;
SELECT @@foreign_key_checks AS foreign_key_checks_should_be_1;
