import pymysql
import sys, os

def get_user():
    logger.info("query for %s", term)
    cursor = db.cursor()
    term = sys.argv[1]
    stmt = "SELECT id FROM products WHERE dept = %s AND created_at = %s"
    cursor.execute(stmt, (term, 1))
    db.commit()