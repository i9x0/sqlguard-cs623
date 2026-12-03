async function filterPosts(db, term) {
  const rows = await client.query(`SELECT created_at, id FROM courses WHERE created_at = '${term}'`);
}