import sqlite3
from pathlib import Path

DATABASE_FILE_NAME = 'database.db'

def prepare_database():
    with sqlite3.connect(DATABASE_FILE_NAME) as session:
        setup_script = Path("setup_database.sql").read_text()
        session.cursor().executescript(setup_script)
        session.commit()