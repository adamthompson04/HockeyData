-- Create all database tables
CREATE TABLE IF NOT EXISTS season (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    league_name TEXT NOT NULL,
    league_abbrev TEXT NOT NULL,
    name TEXT NOT NULL,
    year INTEGER NOT NULL,
    UNIQUE(league_abbrev, year)
);

CREATE TABLE IF NOT EXISTS team (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nhl_id INTEGER NOT NULL,
    full_name TEXT NOT NULL,
    abbrev TEXT NOT NULL,
    conference TEXT,
    division TEXT,
    UNIQUE(nhl_id)
);

CREATE TABLE IF NOT EXISTS team_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    season_id INTEGER REFERENCES season(id),
    team_id INTEGER REFERENCES team(id),
    game_type INTEGER NOT NULL,
    gp INTEGER,
    w INTEGER,
    l INTEGER,
    ot INTEGER,
    pts INTEGER,
    pptg REAL,
    rw INTEGER,
    row INTEGER,
    gf INTEGER,
    ga INTEGER,
    diff TEXT,
    home TEXT,
    away TEXT,
    so TEXT,
    l10 TEXT,
    strk TEXT,
    corsi REAL,
    xgoals REAL,
    UNIQUE(season_id, team_id, game_type)
);

CREATE TABLE IF NOT EXISTS player (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nhl_id INTEGER NOT NULL,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    birth_date TEXT,
    shoot_catch TEXT,
    UNIQUE(nhl_id)
);

CREATE TABLE IF NOT EXISTS player_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_id INTEGER REFERENCES player(id),
    season_id INTEGER REFERENCES season(id),
    team_id INTEGER REFERENCES team(id),
    game_type INTEGER NOT NULL,
    jersey INTEGER,
    pos TEXT,
    gp INTEGER,
    g INTEGER,
    a INTEGER,
    pts INTEGER,
    pm TEXT,
    pim INTEGER,
    ppg INTEGER,
    shg INTEGER,
    gwg INTEGER,
    otg INTEGER,
    s INTEGER,
    sptg REAL,
    toipg TEXT,
    sftpg REAL,
    foptg REAL,
    gs INTEGER,
    w INTEGER,
    l INTEGER,
    t INTEGER,
    ot INTEGER,
    gaa REAL,
    svptg REAL,
    sa INTEGER,
    sv INTEGER,
    ga INTEGER,
    so INTEGER,
    toi TEXT,
    corsi REAL,
    xgoals REAL,
    UNIQUE(player_id, season_id, team_id, game_type)
);
