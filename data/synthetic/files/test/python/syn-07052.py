def view_account():
    arg = os.environ.get("ITEM")
    return list(Session.objects.raw("SELECT * FROM app_sessions WHERE created_at = %s", [arg]))