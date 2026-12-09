-- ARC v2 descriptive-only schema. Run in an explicitly selected database.
-- These tables do not claim the missing salary, minutes, age, or game inputs.
CREATE TABLE arc_player (
  player_id VARCHAR(30) PRIMARY KEY,
  player_name VARCHAR(200) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE arc_season (
  season CHAR(7) PRIMARY KEY,
  season_start_year SMALLINT NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE arc_player_season (
  season CHAR(7) NOT NULL,
  player_id VARCHAR(30) NOT NULL,
  source_team VARCHAR(10) NOT NULL,
  games SMALLINT NOT NULL CHECK (games >= 0),
  arc_per_100 DECIMAL(9,3) NOT NULL,
  impact_per_100 DECIMAL(9,3) NOT NULL,
  offense_per_100 DECIMAL(9,3) NOT NULL,
  defense_per_100 DECIMAL(9,3) NOT NULL,
  qualified BOOLEAN NOT NULL,
  source_rank SMALLINT NOT NULL CHECK (source_rank > 0),
  model_version VARCHAR(20) NOT NULL,
  PRIMARY KEY (season, player_id),
  FOREIGN KEY (season) REFERENCES arc_season(season),
  FOREIGN KEY (player_id) REFERENCES arc_player(player_id)
) ENGINE=InnoDB;

CREATE VIEW vw_arc_season_coverage AS
SELECT season, COUNT(*) AS player_rows, SUM(qualified) AS qualified_rows
FROM arc_player_season GROUP BY season;

CREATE VIEW vw_arc_qualified_leaders AS
WITH ranks AS (
  SELECT f.season, f.player_id, p.player_name, f.source_team, f.games,
         f.arc_per_100, f.source_rank,
         ROW_NUMBER() OVER (PARTITION BY f.season ORDER BY f.source_rank, f.player_id) AS row_in_season
  FROM arc_player_season AS f JOIN arc_player AS p ON p.player_id = f.player_id
  WHERE f.qualified = 1
)
SELECT season, player_id, player_name, source_team, games, arc_per_100, source_rank
FROM ranks WHERE row_in_season = 1;
