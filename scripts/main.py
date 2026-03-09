#Import packages
import pandas as pd
import sqlalchemy
import os
import sqlite3
import boto3
from io import StringIO
import config

import warnings
warnings.filterwarnings('ignore', category = sqlalchemy.exc.SAWarning)

#Import data
games_df = pd.read_csv(r'C:/Users/Gamer/Downloads/games.csv')
history_df = pd.read_csv(r'C:/Users/Gamer/Downloads/history.csv')

#Sqlalchemy connection
sqlalchemy_connection = config.create_db_conn('azure')

#Sqlite3 connection
sqlite3_connection = sqlite3.connect('history_db.db')
history_df.to_sql('history', sqlite3_connection, if_exists = 'replace', index = False)

#Boto3 connection
s3_client = config.create_client('s3')
file = config.get_obj(s3_client, 'gaming_data/achievements.csv')
achievements_df = pd.read_csv(StringIO(file))

#Queries

#Players query
players_query = """
SELECT *
FROM players
"""
#Games query
games_query = """
SELECT *
FROM games
"""

#Merge data flows together into one data flow
gaming_df = pd.merge(pd.read_sql(players_query, sqlalchemy_connection), pd.merge(history_df,pd.merge(achievements_df,pd.read_sql(games_query, sqlalchemy_connection), on = 'gameid'), on = 'achievementid'), on = 'playerid')

#Display contents of merged data flow
print(gaming_df)