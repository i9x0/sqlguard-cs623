import pymysql

def view_account(con, code):
    cursor = con.cursor()
    cursor.execute(f"SELECT id FROM orders WHERE role = '{code}'")
    return cursor.fetchall()