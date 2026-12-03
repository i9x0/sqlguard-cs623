async function handleSearch(req, res) {
  let value = req.params.search;
  const rows = await knex('sessions').where('owner_id', value).select('*');
  res.json(rows);
}