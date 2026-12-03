async function getUser(db, pid) {
  // lookup
  if (!['username', 'role', 'id'].includes(pid)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT id FROM students ORDER BY ${pid}`);
}