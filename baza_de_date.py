import sqlite3

# facem conectarea la baza de date
def get_db_connection():
    conn = sqlite3.connect('spital.db')
    conn.row_factory = sqlite3.Row 
    return conn