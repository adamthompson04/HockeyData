from db import HockeyDB, load_db, query_db
from scraper import scrape_nhl

# Parse command-line arguments
def parse_args():
    import argparse

    # Command-line year validator (default current year)
    def valid_year(value):
        ivalue = int(value)
        if ivalue < 2010:
            raise argparse.ArgumentTypeError(f"Year {value} must be minimum 2010")
        return ivalue

    # Create command-line argument parser
    arg_parser = argparse.ArgumentParser(description="Hockey data statistics")
    arg_parser.add_argument("-o", "--op", metavar="operation", help="Database operation", 
                            choices=["scrape", "load", "query"], default="query")
    arg_parser.add_argument("-y", "--year", metavar="year", help="Game year (season)", 
                            type=valid_year, default="2024")
    arg_parser.add_argument("-s", "--stat", metavar="statistic", help="Statistic to rank: team or player", 
                            choices=["team", "player"], default="team")
    arg_parser.add_argument("-e", "--eval", metavar="criteria", help="Ranking evaluation: goals, corsi or xgoals",
                            choices=["goals", "corsi", "xgoals"], default="goals")

    # Parse arguments
    return arg_parser.parse_args()

# Main application
def main():
    # Parse command-line
    args = parse_args()
    print(f"op: {args.op}, year: {args.year}, stat: {args.stat}, eval: {args.eval}")

    if args.op == "scrape":
        scrape_nhl(args)
    elif args.op == "load":
        load_db(args)
    elif args.op == "query":
        query_db(args)

if __name__ == "__main__":
    main()
