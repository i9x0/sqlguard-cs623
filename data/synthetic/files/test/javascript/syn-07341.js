async function filterPosts(db, status) {
  const id = parseInt(status, 10);
  const rows = await db.query('SELECT id FROM posts WHERE id = ' + id);
}