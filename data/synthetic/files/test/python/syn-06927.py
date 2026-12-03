def build_query(arg):
    return "SELECT phone, price FROM accounts WHERE phone = '" + arg + "'"

import psycopg2

def query_db(request):
    cursor = cnx.cursor()
    arg = request.GET["term"]
    cursor.execute(build_query(arg))
    return cursor.fetchone()