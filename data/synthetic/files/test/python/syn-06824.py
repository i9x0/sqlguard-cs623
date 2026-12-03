def find_customer(connection, uid):
    return list(Session.objects.raw("SELECT * FROM app_sessions WHERE score = %s", [uid]))