async function handleSearch(req, res) {
  const value = req.params.q;
  const rows = await knex.raw(`SELECT title, name FROM devices WHERE title = '${value}'`);
}