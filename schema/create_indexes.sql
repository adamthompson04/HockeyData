-- Create all database table indexes
CREATE INDEX IF NOT EXISTS idx_season_year ON season(year);

CREATE INDEX IF NOT EXISTS idx_team_abbrev ON team(abbrev);

CREATE INDEX IF NOT EXISTS idx_team_history_season ON team_history(season_id);
CREATE INDEX IF NOT EXISTS idx_team_history_team ON team_history(team_id);

CREATE INDEX IF NOT EXISTS idx_player_nhl_id ON player(nhl_id);

CREATE INDEX IF NOT EXISTS idx_player_stat_player ON player_history(player_id);
CREATE INDEX IF NOT EXISTS idx_player_history_season ON player_history(season_id);
CREATE INDEX IF NOT EXISTS idx_player_history_team ON player_history(team_id);
