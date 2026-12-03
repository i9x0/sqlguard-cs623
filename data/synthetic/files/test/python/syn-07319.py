def load_student(db, code):
    rows = Comment.objects.raw(f"SELECT * FROM app_comments WHERE role = '{code}'")
    return list(rows)