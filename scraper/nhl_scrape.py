import os
import csv
import requests
from bs4 import BeautifulSoup

# Local metadata
import db

# Path to saved HTML files
PATH_PAGE_SAMPLES = 'page_samples'

# Path to CSV files
PATH_DATA = 'data'

# Container for team standings data
class NhlTeamStand:
    def __init__(self):
        self.abbrev = None
        self.full_name = None
        self.gp = None
        self.w = None
        self.l = None
        self.ot = None
        self.pts = None
        self.pptg = None
        self.rw = None
        self.row = None
        self.gf = None
        self.ga = None
        self.diff = None
        self.home = None
        self.away = None
        self.so = None
        self.l10 = None
        self.strk = None

    def __str__(self):
        return f'abbrev={self.abbrev}, name={self.full_name}, gp={self.gp}, w={self.w}, l={self.l}, ot={self.ot}, pts={self.pts}, pptg={self.pptg}, rw={self.rw}'

# Container for skater statistics data
class NhlSkaterStat:
    def __init__(self):
        self.nhl_id = None
        self.first_name = None
        self.last_name = None
        self.pos = None
        self.gp = None
        self.g = None
        self.a = None
        self.p = None
        self.pm = None
        self.pim = None
        self.ppg = None
        self.shg = None
        self.gwg = None
        self.otg = None
        self.s = None
        self.sptg = None
        self.toipg = None
        self.sftpg = None
        self.foptg = None

    def __str__(self):
        return f'id={self.nhl_id}, name={self.first_name} {self.last_name}, pos={self.pos}, gp={self.gp}, g={self.g}, a={self.a}, p={self.p}, pm={self.pm}, pim={self.pim}, ppg={self.ppg}'

# Container for goalie statistics data
class NhlGoalieStat:
    def __init__(self):
        self.nhl_id = None
        self.first_name = None
        self.last_name = None
        self.gp = None
        self.gs = None
        self.w = None
        self.l = None
        self.t = None
        self.ot = None
        self.gaa = None
        self.svptg = None
        self.sa = None
        self.sv = None
        self.ga = None
        self.so = None
        self.g = None
        self.a = None
        self.p = None
        self.pim = None
        self.toi = None

    def __str__(self):
        return f'id={self.nhl_id}, name={self.first_name} {self.last_name}, gp={self.gp}, gs={self.gs}, w={self.w}, l={self.l}, t={self.t}, ot={self.ot}, gaa={self.gaa}'

# Scrape all table rows from the team season standings page
def scrape_season_stand_rows(el_tbody):
    season_stand = []

    #el_tr = el_tbody.find('tr', attrs={'rt-tr'})
    for el_tr in el_tbody.find_all('tr', attrs={'rt-tr'}):
        stand = NhlTeamStand()
        td_idx = 1
        for el_td in el_tr.find_all(['td', 'th'], attrs={'rt-td'}):
            match td_idx:
                # case 1:
                #     seq = el_td.string
                case 2:
                    # Extract NHL shortName / abbrev from href URL
                    el_a_team = el_td.find_next('a')
                    if el_a_team:
                        id_href = el_a_team.get('href')
                        if id_href:
                            short_name = id_href.split('https://www.nhl.com/', 1)[1]
                            stand.abbrev = hdb.nhl_teams_by_name.get(short_name)

                    # Extract NHL full_name
                    el_team = el_td.find_next('div', attrs={'team-name'})
                    if el_team:
                        stand.full_name = el_team.text.strip()
                case 3:
                    stand.gp = el_td.text.strip()
                case 4:
                    stand.w = el_td.text.strip()
                case 5:
                    stand.l = el_td.text.strip()
                case 6:
                    stand.ot = el_td.text.strip()
                case 7:
                    stand.pts = el_td.text.strip()
                case 8:
                    stand.pptg = el_td.text.strip()
                case 9:
                    stand.rw = el_td.text.strip()
                case 10:
                    stand.row = el_td.text.strip()
                case 11:
                    stand.gf = el_td.text.strip()
                case 12:
                    stand.ga = el_td.text.strip()
                case 13:
                    el_diff = el_td.find_next('span', attrs={'pos'})
                    if el_diff:
                        stand.diff = el_diff.string
                case 14:
                    stand.home = el_td.text.strip()
                case 15:
                    stand.away = el_td.text.strip()
                case 16:
                    stand.so = el_td.text.strip()
                case 17:
                    stand.l10 = el_td.text.strip()
                case 18:
                    stand.strk = el_td.text.strip()
            td_idx = td_idx + 1
        #print(stand)
        season_stand.append(stand)
    return season_stand

def parse_season_stand(content):
    # Parse content
    soup = BeautifulSoup(content, 'html.parser')
    el_main = soup.body.find('main', id='main-content')
    if el_main:
        el_div_root = el_main.find_next('div', id='root')
        if el_div_root:
            el_tab_league = el_div_root.find_next('div', id='league-tabpanel')
            if el_tab_league:
                el_tbl = el_tab_league.find_next('table', attrs={'rt-table'})
                if el_tbl:
                    el_tbody = el_tbl.find_next('tbody', attrs={'rt-tbody'})
                    if el_tbody:
                        return scrape_season_stand_rows(el_tbody)
                    else:
                        print('no table tbody')
                else:
                    print('no table')
            else:
                print('no league tab')
        else:
            print('no main main-content found')
    else:
        print('no main main-content found')

# Scrape data from the team season standings page
def scrape_season_stand(args, year):
    # Get content from URL
    # url = f'https://www.nhl.com/hurricanes/standings/2025-04-17/league'
    # try:
    #     # Call API and check for exception
    #     resp = requests.get(url)
    #     resp.raise_for_status()

    #     # Dump file
    #     filename = os.path.join(PATH_PAGE_SAMPLES, f'season_dump.html')
    #     with open(filename, mode='w', encoding='utf-8') as file:
    #         file.write(resp.text)

    #     # Parse content
    #     return parse_season_stand(resp.text)
    # except requests.exceptions.RequestException as e:
    #     print(f'Failed to get season standing - {e}')

    # Testing with local HTML file
    filename = os.path.join(PATH_PAGE_SAMPLES, f'stand_{year}.html')
    with open(filename, mode='r') as file:
        content = file.read()
        return parse_season_stand(content)
    return None

# Write the team season standings data to CSV file
def write_season_stand(season_standings, year):
    # Integrity check
    if season_standings is None or len(season_standings) == 0:
        return
    
    # Write each row
    filename = os.path.join(PATH_DATA, f'stand_{year}.csv')
    field_names = season_standings[0].__dict__.keys()
    with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, field_names)
        writer.writeheader()
        for stand in season_standings:
            writer.writerow(stand.__dict__)

# Scrape all table rows from the skaters statistics page
def scrape_skater_stat_rows(el_tbody):
    skater_statistics = []

    # el_tr = el_tbody.find('tr', attrs={'rt-tr'})
    for el_tr in el_tbody.find_all('tr', attrs={'rt-tr'}):
        stat = NhlSkaterStat()
        td_idx = 1
        for el_td in el_tr.find_all(['td', 'th'], attrs={'rt-td'}):
            match td_idx:
                # case 1:
                #     seq = el_td.string
                case 2:
                    el_name = el_td.find_next('a')
                    if el_name:
                        # Extract NHL ID from href URL
                        id_href = el_name.get('href')
                        if id_href:
                            stat.nhl_id = id_href.split('https://www.nhl.com/player/', 1)[1]
                        full_name = el_name.get_text(strip=True)
                        parts = full_name.split()
                        stat.first_name = parts[0].strip('"')
                        stat.last_name = parts[1].strip('"')
                case 3:
                    el_pos = el_td.find_next('span')
                    if el_pos:
                        stat.pos = el_pos.text.strip()
                case 4:
                    stat.gp = el_td.text.strip()
                case 5:
                    stat.g = el_td.text.strip()
                case 6:
                    stat.a = el_td.text.strip()
                case 7:
                    stat.p = el_td.text.strip()
                case 8:
                    stat.pm = el_td.text.strip()
                case 9:
                    stat.pim = el_td.text.strip()
                case 10:
                    stat.ppg = el_td.text.strip()
                case 11:
                    stat.shg = el_td.text.strip()
                case 12:
                    stat.gwg = el_td.text.strip()
                case 13:
                    stat.otg = el_td.text.strip()
                case 14:
                    stat.s = el_td.text.strip()
                case 15:
                    stat.sptg = el_td.text.strip()
                case 16:
                    stat.toipg = el_td.text.strip()
                case 17:
                    stat.sftpg = el_td.text.strip()
                case 18:
                    stat.foptg = el_td.text.strip()
            td_idx = td_idx + 1
        #print(stat)
        skater_statistics.append(stat)
    return skater_statistics

# Scrape all table rows from the goalies statistics page
def scrape_goalie_stat_rows(el_tbody):
    goalie_statistics = []

    el_tr = el_tbody.find('tr', attrs={'rt-tr'})
    for el_tr in el_tbody.find_all('tr', attrs={'rt-tr'}):
        stat = NhlGoalieStat()
        td_idx = 1
        for el_td in el_tr.find_all(['td', 'th'], attrs={'rt-td'}):
            match td_idx:
                # case 1:
                #     seq = el_td.string
                case 2:
                    el_name = el_td.find_next('a')
                    if el_name:
                        # Extract NHL ID from href URL
                        id_href = el_name.get('href')
                        if id_href:
                            stat.nhl_id = id_href.split('https://www.nhl.com/player/', 1)[1]
                        full_name = el_name.get_text(strip=True)
                        parts = full_name.split()
                        stat.first_name = parts[0].strip('"')
                        stat.last_name = parts[1].strip('"')
                case 3:
                    stat.gp = el_td.text.strip()
                case 4:
                    stat.gs = el_td.text.strip()
                case 5:
                    stat.w = el_td.text.strip()
                case 6:
                    stat.l = el_td.text.strip()
                case 7:
                    stat.t = el_td.text.strip()
                case 8:
                    stat.ot = el_td.text.strip()
                case 9:
                    stat.gaa = el_td.text.strip()
                case 10:
                    stat.svptg = el_td.text.strip()
            td_idx = td_idx + 1
        #print(stat)
        goalie_statistics.append(stat)
    return goalie_statistics

def parse_player_stat(content):
    skater_statistics = None
    goalie_statistics = None

    # Parse content
    soup = BeautifulSoup(content, 'html.parser')
    el_main = soup.body.find('main', id='main-content')
    if el_main:
        el_div_root = el_main.find_next('div', id='root')
        if el_div_root:

            # Get skaters
            el_skaters = el_div_root.find('h4', string='Skaters')
            if el_skaters:
                el_tbl_cont = el_skaters.find_next('div', attrs={'rt-table-container'})
                if el_tbl_cont:
                    el_tbl = el_tbl_cont.find_next('table', attrs={'rt-table'})
                    if el_tbl:
                        el_tbody = el_tbl.find_next('tbody', attrs={'rt-tbody'})
                        if el_tbody:
                            skater_statistics = scrape_skater_stat_rows(el_tbody)
                        else:
                            print('no skater table tbody')
                    else:
                        print('no skater table')
                else:
                    print('no skater table div')
            else:
                print('no skater header')

            # Get goalies
            el_goalies = el_div_root.find('h4', string='Goalies')
            if el_goalies:
                el_tbl_cont = el_goalies.find_next('div', attrs={'rt-table-container'})
                if el_tbl_cont:
                    el_tbl = el_tbl_cont.find_next('table', attrs={'rt-table'})
                    if el_tbl:
                        el_tbody = el_tbl.find_next('tbody', attrs={'rt-tbody'})
                        if el_tbody:
                            goalie_statistics = scrape_goalie_stat_rows(el_tbody)
                        else:
                            print('no goalie table tbody')
                    else:
                        print('no goalie table')
                else:
                    print('no goalie table div')
            else:
                print('no goalie header')

        else:
            print('no main main-content found')
    else:
        print('no main main-content found')
    return (skater_statistics, goalie_statistics)
   
def scrape_player_stat(args, year, abbrev):
    skater_statistics = None
    goalie_statistics = None

    # Format URL
    # url = 'https://www.nhl.com/hurricanes/stats/20242025'
    # url = f'https://nhl.com/{shortName}/stats/{year}{year + 1}'
    # try:
    #     # Call API and check for exception
    #     resp = requests.get(url)
    #     resp.raise_for_status()

    #     # Dump file
    #     filename = os.path.join(PATH_PAGE_SAMPLES, f'{shortName}_dump.html')
    #     with open(filename, mode='w', encoding='utf-8') as file:
    #         file.write(resp.text)

    #     # Parse content
    #     skater_statistics, goalie_statistics = parse_player_stat(resp.text)
    # except requests.exceptions.RequestException as e:
    #     print(f'Failed to get season standing - {e}')

    # Parse player statistics NHL page
    #filename = os.path.join(PATH_PAGE_SAMPLES, 'test_player.html')
    filename = os.path.join(PATH_PAGE_SAMPLES, f'stat_{abbrev}_{year}.html')
    print(filename)
    with open(filename, mode='r') as file:
        content = file.read()
        skater_statistics, goalie_statistics = parse_player_stat(content)
    return (skater_statistics, goalie_statistics)

# Write the skater statistics data to CSV file
def write_skater_stat(skater_stats, year, abbrev):
    # Integrity check
    if skater_stats is None or len(skater_stats) == 0:
        return
    
    # Write each row
    filename = os.path.join(PATH_DATA, f'skaters_{abbrev}_{year}.csv')
    field_names = skater_stats[0].__dict__.keys()
    with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, field_names)
        writer.writeheader()
        for stat in skater_stats:
            writer.writerow(stat.__dict__)

# Write the goalie statistics data to CSV file
def write_goalie_stat(goalie_stats, year, abbrev):
    # Integrity check
    if goalie_stats is None or len(goalie_stats) == 0:
        return
    
    # Write each row
    filename = os.path.join(PATH_DATA, f'goalies_{abbrev}_{year}.csv')
    field_names = goalie_stats[0].__dict__.keys()
    with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, field_names)
        writer.writeheader()
        for stat in goalie_stats:
            writer.writerow(stat.__dict__)

def scrape_nhl(args):
    year = 2024

    # Scrape and save team season standings
    season_stand = scrape_season_stand(args, year)
    if season_stand:
        write_season_stand(season_stand, year)

    # Scrape and save team player statistics
    for abbrev in hdb.nhl_teams_by_abbrev.keys():
        print(f'[{abbrev}]')
        skater_statistics, goalie_statistics = scrape_player_stat(args, year, abbrev)
        if skater_statistics:
            write_skater_stat(skater_statistics, year, abbrev)
        if goalie_statistics:
            write_goalie_stat(goalie_statistics, year, abbrev)
