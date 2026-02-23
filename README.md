# Hockey Database


## Create Database
Open an interactive session with the local SQLite database:
```sh
% sqlite3 hockey.db
```

The database scripts are located in the *schema* folder:
- create_tables.sql - creates the database tables
- create_indexes.sql - create the database indexes and constraints
- drop_tables.sql -  drop the database tables (indexes auto drop)


## Application Usage
To simplify screen scraping and anti-bot HTTP request issues, the NHL
HTML page files have been saved locally in the *page_samples* folder.

Scrape the player data from HTML to CSV data files:
```sh
% python main.py -o scrape
```

Load records from CSV data files to database:
```sh
% python main.py -o load -y 2024 
```

Query the data in the database:
```sh
% python main.py -o query -y 2024
```



## Expected Goals Model
This model adds "quality of goal" by factoring in the distance from the net, angle
of the shot, type of shot, and what events were involved in the play. 

The NHL API provides play-by-play game event data that is used to compute the
scoring probability of each shot. The model looks at the time between shots to
determine if a goal was a rebound or deflection into the net.

This project data sample is based on the NHL 2024/25 regular season.



# Screen Scraping from NHL
NHL pages are challenging to scrape because the pages contain significant JavaScript code that
dynamically renders advertising content and run anti-bot defences that require browser cookies. 
The BeautifulSoup library can only parse HTML source code and cannot wait for a page to settle.
For this reason, the NHL pages have been locally saved to the page_samples folder.

Alternative libraries exist, including curl_cffi, camoufox, hrequests, or playright which are 
capable of waiting for the dynamic content to render.

## Team Standings
The team standings page is scraped using BeautifulSoup. 
Example 2024/25 regular season URL: https://www.nhl.com/hurricanes/standings/2025-04-17/league

The team fields extracted are:
| gp | games played |
| w | wins |
| l | losses |
| ot | overtime losses |
| pts | points |
| p% | point percentage |
| rw | regulation wins |
| row | regulation plus overtime wins |
| gf | goals for |
| ga | goals against |
| diff | goal differencial |
| home | home record |
| away | away record |
| s/o | shootout record |
| l10 | last ten record |
| strk | streak |


## Player Statistics
The team player statistics page is scraped using BeautifulSoup. 
Example 2024/25 regular season URL: https://www.nhl.com/hurricanes/stats/20242025
Example 2024/25 playoff season URL: https://www.nhl.com/hurricanes/stats/20242025/3

The skater fields extracted are:
| pos | position |
| gp | games played |
| g | goals |
| a | assists |
| pts | points |
| +/- | plus-minus |
| pim | penalty minutes |
| ppg | power play goals |
| shg | short-handed goals |
| gwg | game winning goals |
| otg | overtime goals |
| s | shots on goal |
| s% | shot percentage |
| toi/g | time on ice per game |
| sft/g | shifts per game |
| fo% | faceoff percentage |

The goalie fields extracted are:
| gp | games played |
| gs | games started |
| w | wins |
| l | losses |
| t | ties |
| ot | overtime losses |
| gaa | goals against average |
| sv% | save percentage |
| sa | shots against |
| sv | saves |
| ga | goals against |
| so | shutouts |
| g | goals |
| a | assists |
| pts | points |
| pim | penalty minutes |
| toi | time on ice |


# Example Database Queries

Open an interactive session with the local SQLite database:
```sh
% sqlite3 hockey.db
```

## Sample Seasn Queries
Query the league seasons:
```sql
> select * from season;
```

## Sample Team Queries
Query the teams in the Eastern conference:
```sql
> select * from team where conference = 'E';
```

Query the team with abbreviation 'tor':
```sql
> select * from team where abbrev = 'tor';
```

Query the team history ranked by season points descending:
```sql
> select t.full_name, th.w, th.l, th.pts 
  from team_history th join team t on th.team_id = t.id 
  order by th.pts desc;
```

## Sample Player Queries
Query the players with last name starting with 'mat':
```sql
> select * from player where last_name like 'mat%';
```

Query the player with NHL identifier 8479318 (Austin Matthews):
```sql
> select * from player where nhl_id = 8479318;
```

Query the players on the roster for team 'tor':
```sql
> select p.first_name || ' ' || p.last_name as full_name, ph.pos, ph.pts 
  from player_history ph join team t on ph.team_id = t.id 
  join player p on ph.player_id = p.id 
  where t.abbrev = 'tor';
```

Query player history with NHL identifier 847931 (Austin Matthews):
```sql
> select p.first_name || ' ' || p.last_name as full_name, ph.pos, ph.pts 
  from player_history ph join player p on ph.player_id = p.id 
  where p.nhl_id = 8479318;
```

Query players who switched teams more than 2 times during the season, the teams 
they played for and how many points per team:
```sql
> select p.first_name || ' ' || p.last_name as full_name, t.abbrev, ph.pts 
  from player p
  join player_history ph on ph.player_id = p.id
  join team t on ph.team_id = t.id 
  where p.id in (
    select player_id from player_history group by player_id, season_id
    having count(distinct team_id) > 2);
```

Repeat the previous query using common table expression (CTE) format and group
by name, list team abbreviations and sum points:
```sql
with traded_player as (
    select player_id, season_id
    from player_history 
    group by player_id, season_id
    having count(distinct team_id) > 2
),
player_stint as (
    select p.first_name || ' ' || p.last_name as full_name, t.abbrev, ph.pts
    from traded_player tp
    join player_history ph on ph.player_id = tp.player_id and ph.season_id = tp.season_id
    join team t on ph.team_id = t.id
    join player p on tp.player_id = p.id
)
select full_name, group_concat(abbrev,' '), sum(pts) from player_stint group by full_name;
```