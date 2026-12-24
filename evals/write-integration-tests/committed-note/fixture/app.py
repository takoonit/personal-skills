import sqlite3
from contextlib import closing


def save(path, key, body):
    with closing(sqlite3.connect(path)) as db:
        db.execute("CREATE TABLE IF NOT EXISTS notes (id TEXT PRIMARY KEY, body TEXT)")
        db.execute("INSERT INTO notes VALUES (?, ?)", (key, body))
        db.commit()
