async function filterPosts(req, res) {
  let value = req.query.username;
  const rows = await knex.raw(`SELECT id, title FROM courses WHERE id = '${value}'`);
  res.json(rows);
}