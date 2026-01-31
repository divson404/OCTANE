from typing import List
import sqlite3

db_name = "animes.db"

def initialize_db():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS animes (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            episodes TEXT NOT NULL,
            genre TEXT NOT NULL
        )
''')
    conn.commit()
    conn.close()

initialize_db()

class Anime:
    def __init__(
            self, 
            title: str, 
            episodes: int, 
            genre: list
            ):
        self.title = title
        self.episodes = episodes
        self.genre = genre


