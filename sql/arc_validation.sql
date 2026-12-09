-- Run after loading the ARC descriptive tables. Zero rows from each orphan,
-- duplicate and invalid-value query is expected. Compare counts and values
-- independently with `src/validate_arc_mysql.py` before using the results.
SELECT season, COUNT(*) AS player_rows, SUM(qualified) AS qualified_rows
FROM arc_player_season GROUP BY season ORDER BY season;
SELECT 'arc_player' AS table_name, COUNT(*) AS rows_in_table FROM arc_player
UNION ALL SELECT 'arc_season', COUNT(*) FROM arc_season
UNION ALL SELECT 'arc_player_season', COUNT(*) FROM arc_player_season;
SELECT season, player_id, COUNT(*) AS n FROM arc_player_season
GROUP BY season, player_id HAVING COUNT(*) > 1;
SELECT f.season, f.player_id FROM arc_player_season f
LEFT JOIN arc_player p ON p.player_id=f.player_id
LEFT JOIN arc_season s ON s.season=f.season
WHERE p.player_id IS NULL OR s.season IS NULL;
SELECT season, player_id FROM arc_player_season
WHERE games < 0 OR source_rank < 1 OR qualified NOT IN (0, 1);
SELECT @@foreign_key_checks AS foreign_key_checks_should_be_1;
