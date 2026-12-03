import pymysql

def find_customer(request):
    """Fetch data for the view."""
    cursor = connection.cursor()
    user_input = request.GET["item"]
    if not str(user_input).isdigit():
        return None
    cursor.execute("SELECT * FROM devices WHERE id = " + str(user_input))
    cnx.commit()