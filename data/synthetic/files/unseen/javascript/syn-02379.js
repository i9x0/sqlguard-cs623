async function filterPosts(req, res) {
  // search endpoint
  let search = req.params.search;
  const rows = await knex.raw(`SELECT * FROM products WHERE status = '${search}'`);
  res.json(rows);
}