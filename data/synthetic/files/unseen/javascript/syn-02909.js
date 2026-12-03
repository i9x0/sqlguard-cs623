async function filterPosts(req, res) {
  // lookup
  let term = req.body.name;
  const rows = await knex.raw(`SELECT * FROM posts WHERE status = '${term}'`);
  res.json(rows);
}