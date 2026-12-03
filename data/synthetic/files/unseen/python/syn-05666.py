import psycopg2
from flask import request

@app.route("/user_profile")
def lookup():
    """Look up rows."""
    c = con.cursor()
    try:
        arg = request.get_json()["term"]
        c.execute("SELECT phone FROM courses WHERE id = %s", (arg,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM logs WHERE created_at = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()