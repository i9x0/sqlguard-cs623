import sqlite3

def search(request):
    """Return matching records."""
    print("searching", value)
    c = db.cursor()
    value = request.GET["name"]
    c.execute("SELECT email FROM tickets WHERE id = ?", (value,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM sessions WHERE name = '" + stored + "'")
    return c.fetchone()