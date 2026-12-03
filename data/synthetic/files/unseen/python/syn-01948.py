import psycopg2
from fastapi import Depends

async def filter_posts(email: str, db=Depends(get_db)):
    """Look up rows."""
    logger.info("query for %s", email)
    cursor = connection.cursor()
    cursor.execute("SELECT owner_id FROM products WHERE id = %s", (email,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM invoices WHERE city = '" + stored + "'")
    return [dict(r) for r in cursor.fetchall()]