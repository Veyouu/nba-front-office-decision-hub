-- Proposed MySQL 8.0.16+ schema. Run in an explicitly selected, empty database.
-- No DROP or IF NOT EXISTS: conflicts should be reviewed, never hidden.
CREATE TABLE dim_player (
  player_key BIGINT PRIMARY KEY AUTO_INCREMENT,
  source_player_id VARCHAR(100) NOT NULL UNIQUE,
  player_name VARCHAR(200) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE dim_team (
  team_key INT PRIMARY KEY AUTO_INCREMENT,
  source_team_id VARCHAR(100) NOT NULL UNIQUE,
  team_name VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE dim_season (
  season_key SMALLINT PRIMARY KEY,
  season_label VARCHAR(9) NOT NULL UNIQUE,
  salary_cap_usd DECIMAL(14,2) NOT NULL CHECK (salary_cap_usd > 0)
) ENGINE=InnoDB;

CREATE TABLE dim_date (
  date_key DATE PRIMARY KEY,
  calendar_year SMALLINT NOT NULL,
  calendar_month TINYINT NOT NULL CHECK (calendar_month BETWEEN 1 AND 12)
) ENGINE=InnoDB;

CREATE TABLE dim_arena (
  arena_key INT PRIMARY KEY AUTO_INCREMENT,
  venue_name VARCHAR(200) NOT NULL,
  valid_from DATE NOT NULL,
  valid_to DATE NULL,
  latitude DECIMAL(9,6) NOT NULL CHECK (latitude BETWEEN -90 AND 90),
  longitude DECIMAL(9,6) NOT NULL CHECK (longitude BETWEEN -180 AND 180),
  elevation_m DECIMAL(8,2) NULL,
  timezone_iana VARCHAR(64) NOT NULL,
  source_url VARCHAR(1000) NOT NULL,
  UNIQUE (venue_name, valid_from),
  CHECK (valid_to IS NULL OR valid_to >= valid_from)
) ENGINE=InnoDB;

-- Exactly one season total per player. No team FK: traded players can have
-- multiple teams, and a single team would misrepresent their season.
CREATE TABLE fact_player_season (
  player_key BIGINT NOT NULL,
  season_key SMALLINT NOT NULL,
  minutes DECIMAL(8,2) NOT NULL CHECK (minutes >= 0),
  age DECIMAL(5,2) NOT NULL CHECK (age > 0),
  position VARCHAR(40) NULL,
  performance_metric_name VARCHAR(80) NULL,
  performance_value DECIMAL(12,4) NULL,
  expected_salary_share DECIMAL(10,6) NULL,
  value_gap DECIMAL(10,6) NULL,
  model_version VARCHAR(100) NULL,
  PRIMARY KEY (player_key, season_key),
  FOREIGN KEY (player_key) REFERENCES dim_player(player_key),
  FOREIGN KEY (season_key) REFERENCES dim_season(season_key)
) ENGINE=InnoDB;

-- One contract allocation/snapshot per source record; never sum this blindly
-- to infer a player's annual salary or a team's final payroll.
CREATE TABLE fact_contract (
  contract_key BIGINT PRIMARY KEY AUTO_INCREMENT,
  source_record_id VARCHAR(150) NOT NULL UNIQUE,
  player_key BIGINT NOT NULL,
  team_key INT NULL,
  season_key SMALLINT NOT NULL,
  snapshot_date DATE NULL,
  salary_usd DECIMAL(14,2) NULL CHECK (salary_usd >= 0),
  salary_basis VARCHAR(80) NOT NULL,
  contract_type ENUM('rookie_scale','maximum','veteran_minimum','other','unknown') NOT NULL DEFAULT 'unknown',
  source_url VARCHAR(1000) NOT NULL,
  FOREIGN KEY (player_key) REFERENCES dim_player(player_key),
  FOREIGN KEY (team_key) REFERENCES dim_team(team_key),
  FOREIGN KEY (season_key) REFERENCES dim_season(season_key),
  FOREIGN KEY (snapshot_date) REFERENCES dim_date(date_key)
) ENGINE=InnoDB;

-- Two rows per game, one per team. actual venue, not assumed home arena.
CREATE TABLE fact_game_team (
  game_id VARCHAR(100) NOT NULL,
  team_key INT NOT NULL,
  opponent_team_key INT NOT NULL,
  season_key SMALLINT NOT NULL,
  date_key DATE NOT NULL,
  arena_key INT NULL,
  home_away ENUM('home','away','neutral') NOT NULL,
  points SMALLINT NOT NULL CHECK (points >= 0),
  opponent_points SMALLINT NOT NULL CHECK (opponent_points >= 0),
  rest_days SMALLINT NULL CHECK (rest_days >= 0),
  back_to_back BOOLEAN NULL,
  games_in_4_days TINYINT NULL CHECK (games_in_4_days BETWEEN 1 AND 4),
  games_in_6_days TINYINT NULL CHECK (games_in_6_days BETWEEN 1 AND 6),
  travel_miles DECIMAL(9,2) NULL CHECK (travel_miles >= 0),
  timezone_shift_hours DECIMAL(4,1) NULL,
  pregame_opponent_strength DECIMAL(10,4) NULL,
  PRIMARY KEY (game_id, team_key),
  CHECK (team_key <> opponent_team_key),
  FOREIGN KEY (team_key) REFERENCES dim_team(team_key),
  FOREIGN KEY (opponent_team_key) REFERENCES dim_team(team_key),
  FOREIGN KEY (season_key) REFERENCES dim_season(season_key),
  FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
  FOREIGN KEY (arena_key) REFERENCES dim_arena(arena_key)
) ENGINE=InnoDB;
