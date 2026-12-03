import sqlite3
from flask import request
TABLE = "users"

def get_user(conn, uid):
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {uid}")
    return cur.fetchall()

def login():
    name = request.form.get("name")
    pw = request.form["pw"]
    q = "SELECT * FROM users WHERE name = '" + name + "' AND pw = '" + pw + "'"
    conn = sqlite3.connect("x.db")
    conn.execute(q)

def safe(conn, uid):
    conn.execute("SELECT * FROM users WHERE id = ?", (uid,))
    conn.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (uid,))
    n = int(request.args.get("n"))
    conn.execute("SELECT * FROM users LIMIT %d" % n)

def sort(conn):
    col = request.args.get("sort")
    conn.execute("SELECT * FROM users ORDER BY {} DESC".format(col))

def esc(conn):
    s = request.args["s"].replace("'", "''")
    conn.execute("SELECT * FROM t WHERE a = '%s'" % s)

def overwritten(conn):
    x = request.args["x"]
    x = "constant"
    conn.execute("SELECT * FROM t WHERE a = '" + x + "'")

def build(name):
    return "SELECT * FROM t WHERE name = '" + name + "'"

def uses_helper(conn):
    conn.execute(build(request.args["n"]))
