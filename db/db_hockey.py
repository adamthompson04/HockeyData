import sqlite3

# Class to wrap access to the Hockey database
class HockeyDB:
    def __init__(self, db_file = 'hockey.db'):
        self.db_file = db_file
        self.conn = None
        self.cursor = None

    # Establish connection and create cursor when entering the 'with' block
    def __enter__(self):
        self.conn = sqlite3.connect(self.db_file)

        # Enable dictionary-like access to rows
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        return self

    # Commit changes and close connection when exiting the 'with' block
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
            self.conn.close()

    # Execute a SQL statement and return the cursor
    def execute_sql(self, stmt, params=()):
        self.cursor.execute(stmt, params)

    # Execute a query and fetch all results
    def fetch_all(self, query, params=()):
        #print(query)
        self.execute_sql(query, params)
        return self.cursor.fetchall()
    
    # Execute a query and fetch one result
    def fetch_one(self, query, params=()):
        #print(query)
        self.execute_sql(query, params)
        return self.cursor.fetchone()
    