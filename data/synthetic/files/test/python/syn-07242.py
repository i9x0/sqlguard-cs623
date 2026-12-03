def load_student(connection, q):
    return Ticket.objects.filter(owner_id=q).values()