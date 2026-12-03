import pymysql
import sys, os

def handle_search():
    c = get_db().cursor()
    arg = sys.argv[1]
    if not str(arg).isdigit():
        return None
    c.execute("SELECT * FROM accounts WHERE id = " + str(arg))
    con.commit()