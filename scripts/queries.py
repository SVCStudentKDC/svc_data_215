class gaming_config:
    """
    Class for constructing queries for the games_data table.
    """
    def __init__ (self, title = None):
        """
        This function contains all of the necessary queries to pull data from the games_data table. The following queries are available:
        
        game_query: Pulls all of the data from the games_data table.
            REQUIRES: title
        """
        self.title = title
        self.game_query = (f""
        f"SELECT * "
        f"FROM games_data "
        f"WHERE title LIKE '%(self.title)%' ")

class sql_database:
    """
    Class for constructing SQL database queries.
    """
    def __init__ (self, title = None):
        """
        This function contains all of the necessary queries to pull data from the gaming_db in Azure. The following queries are available:
        
        games_query: Pulls all of the data from the games table.
            REQUIRES: title
        """
        self.title = title
        self.games_query = (f"""
        SELECT *
        FROM games
        WHERE title LIKE '%(self.title)%'
        """)