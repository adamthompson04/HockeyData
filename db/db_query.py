import db

# Query all seasons
def query_all_seasons():
    with db.HockeyDB() as hdb:
        results = hdb.fetch_all(
            f'''
            SELECT s.id, s.league_name, s.league_abbrev, s.name, s.year
            FROM season s
            ''')
        for result in results:
            print(f"season id: {result['id']}, abbrev: {result['league_abbrev']}, name: {result['name']}, year: {result['year']}")
        return results

# Query season by year
def query_season_by_year(year):
    with db.HockeyDB() as hdb:
        result = hdb.fetch_one(
            f'''
            SELECT s.id, s.league_name, s.league_abbrev, s.name, s.year
            FROM season s
            WHERE s.year = {year}
            ''')
        print(f"season id: {result['id']}, abbrev: {result['league_abbrev']}, name: {result['name']}, year: {result['year']}")
        return result

# Query all teams
def query_all_teams():
    with db.HockeyDB() as hdb:
        results = hdb.fetch_all(
            f'''
            SELECT t.id, t.nhl_id, t.full_name, t.abbrev, t.conference, t.division
            FROM team t
            ''')
        for result in results:
            print(f"team id: {result['id']}, nhl_id: {result['nhl_id']}, full_name: {result['full_name']}, abbrev: {result['abbrev']}")
        return result

# Query team by abbrev
def query_team_by_abbrev(abbrev):
    with db.HockeyDB() as hdb:
        result = hdb.fetch_one(
            f'''
            SELECT t.id, t.nhl_id, t.full_name, t.abbrev, t.conference, t.division
            FROM team t
            WHERE t.abbrev = '{abbrev}'
            ''')
        print(f"team id: {result['id']}, nhl_id: {result['nhl_id']}, full_name: {result['full_name']}, abbrev: {result['abbrev']}")
        return result

def query_all_team_history():
    return None

# Query team history by team abbrev
def query_team_history_by_team(abbrev):
    with db.HockeyDB() as hdb:
        results = hdb.fetch_all(
            f'''
            SELECT t.full_name, t.abbrev, s.name AS season, th.gp, th.w, th.l, th.ot, th.pts, th.pptg
            FROM team_history th
            JOIN team t ON th.team_id = t.id
            JOIN season s ON th.season_id = s.id
            WHERE t.abbrev = '{abbrev}'
            ORDER BY s.year DESC
            ''')
        for result in results:
            print(f'''teamhist full_name: {result['full_name']}, season: {result['season']}, 
                  gp: {result['gp']}, wins: {result['w']}, loss: {result['l']}, ot: {result['ot']}, pts: {result['pts']}, pptg: {result['pptg']}''')
        return results

# Query team history rank for a season (year), rank by points
def query_team_rank_by_pts(year):
    with db.HockeyDB() as hdb:
        results = hdb.fetch_all(
            f'''
            SELECT t.full_name, t.abbrev, s.name AS season, th.gp, th.w, th.l, th.ot, th.pts, th.pptg
            FROM team_history th
            JOIN team t ON th.team_id = t.id
            JOIN season s ON th.season_id = s.id
            WHERE s.year = {year}
            ORDER BY th.pts DESC
            ''')
        for result in results:
            stats = f"gp: {result['gp']}, wins: {result['w']}, loss: {result['l']}, ot: {result['ot']}, pts: {result['pts']}, pptg: {result['pptg']}"
            print(f"teamhist full_name: {result['full_name']}, season: {result['season']}, {stats}")
        return results

# Query player by NHL ID
def query_player_by_id(nhl_id):
    with db.HockeyDB() as hdb:
        result = hdb.fetch_one(
            f'''
            SELECT p.id, p.nhl_id, p.first_name, p.last_name
            FROM player p
            WHERE p.nhl_id = {nhl_id}
            ''')
        full_name = f"{result['first_name']} {result['last_name']}"
        print(f"player nhl_id: {result['nhl_id']}, full_name: {full_name}")
        return result

# Query player history by NHL ID
def query_player_history_by_id(nhl_id):
    with db.HockeyDB() as hdb:
        results = hdb.fetch_all(
            f'''
            SELECT p.nhl_id, p.first_name, p.last_name, t.abbrev, s.name AS season, 
                ph.pos, ph.gp, ph.g, ph.a, ph.pts, ph.pm, ph.pim
            FROM player_history ph
            JOIN player p ON ph.player_id = p.id
            JOIN team t ON ph.team_id = t.id
            JOIN season s ON ph.season_id = s.id
            WHERE p.nhl_id = {nhl_id}
            ORDER BY s.year DESC
            ''')
        for result in results:
            full_name = f"{result['first_name']} {result['last_name']}"
            stats = f"pos: {result['pos']}, gp: {result['gp']}, g: {result['g']}, a: {result['a']}, pts: {result['pts']}, pm: {result['pm']}, pim: {result['pim']}"
            print(f"playerhist nhl_id {result['nhl_id']}, full_name: {full_name}, team: {result['abbrev']}, season: {result['season']}, {stats}")
        return results

# Query player history rank for a season (year), rank by points??
def query_player_rank_by_team_year_pts(abbrev, year):
    with db.HockeyDB() as hdb:
        # Skaters
        results = hdb.fetch_all(
            f'''
            SELECT p.nhl_id, p.first_name, p.last_name, t.abbrev, s.name AS season, 
                ph.pos, ph.gp, ph.g, ph.a, ph.pts, ph.gaa
            FROM player_history ph
            JOIN player p ON ph.player_id = p.id
            JOIN team t ON ph.team_id = t.id
            JOIN season s ON ph.season_id = s.id
            WHERE s.year = {year} AND t.abbrev = '{abbrev}' AND ph.pos != 'G'
            ORDER BY ph.pts DESC
            ''')
        for result in results:
            full_name = f"{result['first_name']} {result['last_name']}"
            stats = f"pos: {result['pos']}, gp: {result['gp']}, g: {result['g']}, a: {result['a']}, pts: {result['pts']}, gaa: {result['gaa']}"
            print(f"playerhist nhl_id {result['nhl_id']}, full_name: {full_name}, team: {result['abbrev']}, season: {result['season']}, {stats}")
        print()

        # Goalies
        results = hdb.fetch_all(
            f'''
            SELECT p.nhl_id, p.first_name, p.last_name, t.abbrev, s.name AS season, 
                ph.pos, ph.gp, ph.g, ph.a, ph.pts, ph.gaa
            FROM player_history ph
            JOIN player p ON ph.player_id = p.id
            JOIN team t ON ph.team_id = t.id
            JOIN season s ON ph.season_id = s.id
            WHERE s.year = {year} AND t.abbrev = '{abbrev}' AND ph.pos = 'G'
            ORDER BY ph.gp AND ph.gaa DESC
            ''')
        for result in results:
            full_name = f"{result['first_name']} {result['last_name']}"
            stats = f"pos: {result['pos']}, gp: {result['gp']}, g: {result['g']}, a: {result['a']}, pts: {result['pts']}, gaa: {result['gaa']}"
            print(f"playerhist nhl_id {result['nhl_id']}, full_name: {full_name}, team: {result['abbrev']}, season: {result['season']}, {stats}")
        return results

# Database queries
def query_db(args):

    # Get year
    year = args.year

    # Season queries
    # query_all_seasons()
    # query_season_by_year(year)

    # Team queries
    # query_all_teams()
    # query_team_by_abbrev('tor')

    # Team history queries
    # query_team_history_by_team('tor')
    # query_team_rank_by_pts(year)

    # Player queries
    # query_player_by_id(8479318)

    # Player history queries
    # query_player_history_by_id(8479318)
    query_player_rank_by_team_year_pts('tor', year)
