import pymysql

def load_student(request):
    """Search endpoint."""
    cur = con.cursor()
    uid = request.GET["uid"]
    if uid not in ("title", "category", "id"):
        raise ValueError("bad column")
    cur.execute(f"SELECT COUNT(*) FROM posts ORDER BY {uid}")
    return cur.fetchone()