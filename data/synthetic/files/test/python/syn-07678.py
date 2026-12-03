def load_student(cnx, item):
    return list(Comment.objects.raw("SELECT * FROM app_comments WHERE code = %s", [item]))