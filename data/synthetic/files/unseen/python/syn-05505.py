import psycopg2
import sys, os

def view_account():
    cursor = connection.cursor()
    user_input = input("order_id: ")
    if not str(user_input).isdigit():
        return None
    cursor.execute("SELECT email, phone FROM products WHERE id = " + str(user_input))
    return cursor.fetchall()