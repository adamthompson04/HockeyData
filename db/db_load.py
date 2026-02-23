import os
import csv

# Local metadata
#from db import HockeyDB
import db

# Path to CSV files
PATH_DATA = 'data'

# Load the season table from CSV file records.
def load_seasons_csv():
    filename = os.path.join(PATH_DATA, 'seasons.csv')
    with db.HockeyDB() as hdb:
        # Read CSV file, prevent blank lines
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Insert season
                params = (row['league_name'], row['league_abbrev'], row['name'], row['year'])
                hdb.execute_sql(
                    '''
                    INSERT INTO season (league_name, league_abbrev, name, year)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT (league_abbrev, year)
                    DO NOTHING
                    ''', params)

# Load the team table from CSV file records.
# For reference to the NHL API use the NHL team ID (nhl_id).
def load_teams_csv():
    filename = os.path.join(PATH_DATA, 'teams.csv')
    with db.HockeyDB() as hdb:
        # Read CSV file, prevent blank lines
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Insert team
                params = (row['nhl_id'], row['full_name'], row['abbrev'], row['conference'], row['division'])
                hdb.execute_sql(
                    '''
                    INSERT INTO team (nhl_id, full_name, abbrev, conference, division)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT (nhl_id)
                    DO UPDATE SET nhl_id = EXCLUDED.nhl_id
                    ''', params)


def load_team_standings_csv(year, game_type):
    filename = os.path.join(PATH_DATA, f'stand_{year}.csv')
    with db.HockeyDB() as hdb:
        # Get ID of NHL season year
        values = hdb.fetch_one(f"SELECT id FROM season WHERE year = {year}")
        season_id = values['id']
        # print(f'params season {season_id}')

        # Read CSV file, prevent blank lines
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Get ID of NHL team abbrev
                abbrev = row['abbrev']
                values = hdb.fetch_one(f"SELECT id FROM team WHERE abbrev = '{abbrev}'")
                team_id = values['id']
                print(f'params season {season_id}, team {team_id}')

                # Insert team
                params = (season_id, team_id, game_type, row['gp'], row['w'], row['l'], row['ot'], row['pts'], row['pptg'], row['rw'], row['row'],
                          row['gf'], row['ga'], row['diff'], row['home'], row['away'], row['so'], row['l10'], row['strk'])
                hdb.execute_sql(
                    '''
                    INSERT INTO team_history (season_id, team_id, game_type, gp, w, l, ot, pts, pptg, rw, row,
                        gf, ga, diff, home, away, so, l10, strk)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT (season_id, team_id, game_type)
                    DO UPDATE SET season_id = EXCLUDED.season_id, team_id = EXCLUDED.team_id, game_type = EXCLUDED.game_type
                    ''', params)

# Load player statistics from CSV file records
def load_skater_statistics_csv(year, game_type, abbrev):
    filename = os.path.join(PATH_DATA, f'skaters_{abbrev}_{year}.csv')
    with db.HockeyDB() as hdb:
        # Get ID of NHL season year
        values = hdb.fetch_one(f"SELECT id FROM season WHERE year = {year}")
        season_id = values['id']

        # Get ID of NHL team abbrev
        values = hdb.fetch_one(f"SELECT id FROM team WHERE abbrev = '{abbrev}'")
        team_id = values['id']
        # print(f'params season {season_id}, team_id {team_id}')
        
        # Read CSV file, prevent blank lines
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Insert player
                params = (row['nhl_id'], row['first_name'], row['last_name'])
                values = hdb.fetch_one(
                    '''
                    INSERT INTO player (nhl_id, first_name, last_name)
                    VALUES (?, ?, ?)
                    ON CONFLICT (nhl_id)
                    DO UPDATE SET nhl_id = EXCLUDED.nhl_id
                    RETURNING id
                    ''', params)
                player_id = values[0]
                # print(f'player_id {player_id} - {params}')

                # Insert skater history
                params = (season_id, team_id, player_id, game_type, row['pos'], row['gp'], row['g'], row['a'], row['p'], row['pm'], 
                          row['pim'], row['ppg'], row['shg'], row['gwg'], row['otg'], row['s'], row['sptg'], row['toipg'], 
                          row['sftpg'], row['foptg'])
                hdb.execute_sql(
                    '''
                    INSERT INTO player_history (season_id, team_id, player_id, game_type, pos, gp, g, a, pts, pm, 
                        pim, ppg, shg, gwg, otg, s, sptg, toipg, sftpg, foptg)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT (player_id, season_id, team_id, game_type)
                    DO UPDATE SET player_id = EXCLUDED.player_id, season_id = EXCLUDED.season_id, team_id = EXCLUDED.team_id,
                        game_type = EXCLUDED.game_type
                    ''', params)

# Load goalie statistics from CSV file records
def load_goalie_statistics_csv(year, game_type, abbrev):
    filename = os.path.join(PATH_DATA, f'goalies_{abbrev}_{year}.csv')
    with db.HockeyDB() as hdb:
        # Get ID of NHL season year
        values = hdb.fetch_one(f"SELECT id FROM season WHERE year = {year}")
        season_id = values['id']

        # Get ID of NHL team abbrev
        values = hdb.fetch_one(f"SELECT id FROM team WHERE abbrev = '{abbrev}'")
        team_id = values['id']
        # print(f'params season {season_id}, team_id {team_id}')
        
        # Read CSV file, prevent blank lines
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Insert player
                params = (row['nhl_id'], row['first_name'], row['last_name'])
                values = hdb.fetch_one(
                    '''
                    INSERT INTO player (nhl_id, first_name, last_name)
                    VALUES (?, ?, ?)
                    ON CONFLICT (nhl_id)
                    DO UPDATE SET nhl_id = EXCLUDED.nhl_id
                    RETURNING id
                    ''', params)
                player_id = values[0]
                # print(f'player_id {player_id} - {params}')

                # Insert goalie history
                params = (season_id, team_id, player_id, game_type, 'G', row['gp'], row['gs'], row['w'], row['l'], row['t'], 
                          row['ot'], row['gaa'], row['svptg'], row['sa'], row['sv'], row['ga'], row['so'], row['g'], row['a'], 
                          row['p'], row['pim'], row['toi'])
                hdb.execute_sql(
                    '''
                    INSERT INTO player_history (season_id, team_id, player_id, game_type, pos, gp, gs, w, l, t, 
                        ot, gaa, svptg, sa, sv, ga, so, g, a, pts, pim, toi)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT (player_id, season_id, team_id, game_type)
                    DO UPDATE SET player_id = EXCLUDED.player_id, season_id = EXCLUDED.season_id, team_id = EXCLUDED.team_id,
                        game_type = EXCLUDED.game_type
                    ''', params)

# Reload the database by first deleting previous records
def delete_all_records(args):
    with db.HockeyDB() as hdb:
        hdb.execute_sql('DELETE FROM player_history')
        hdb.execute_sql('DELETE FROM player')
        hdb.execute_sql('DELETE FROM team_history')
        hdb.execute_sql('DELETE FROM team')
        hdb.execute_sql('DELETE FROM season')

# Load the database from CSV data files
def load_db(args):
    # Get year
    year = args.year

    # Clear all existing records
    # delete_all_records(args)

    # Load data from seasons file
    load_seasons_csv()

    # Load data from teams file
    load_teams_csv()

    # Load data from team history file
    game_type = 2  # regular season
    load_team_standings_csv(year, game_type)

    # Load data from all players files
    for abbrev in db.nhl_teams_by_abbrev.keys():
        load_skater_statistics_csv(year, game_type, abbrev)
        load_goalie_statistics_csv(year, game_type, abbrev)
