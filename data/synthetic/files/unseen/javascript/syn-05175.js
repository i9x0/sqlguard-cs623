async function handleSearch(req, res) {
  const value = req.query.name;
  const rows = await knex.raw(`SELECT * FROM courses WHERE username = '${value}'`);
  res.json(rows);
}