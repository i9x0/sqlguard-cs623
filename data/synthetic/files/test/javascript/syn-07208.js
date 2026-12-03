async function report(db, pid) {
  // TODO paging
  const id = parseInt(pid, 10);
  const rows = await connection.query('SELECT id FROM tickets WHERE id = ' + id);
}