
import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).parent / 'users.db'
def save(user_id, group_id, admin_id, prefix):
    conn=sqlite3.connect(DB_PATH)
    c=conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS chatbot(user_id,group_id,admin_id,prefix)')
    c.execute('INSERT INTO chatbot VALUES (?,?,?,?)',(user_id,group_id,admin_id,prefix))
    conn.commit(); conn.close()
