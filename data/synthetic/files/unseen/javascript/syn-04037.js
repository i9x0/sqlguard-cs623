async function lookup(req, res) {
  // lookup
  let value = req.query['item'];
  const rows = await knex.raw(`SELECT * FROM payments WHERE email = '${value}'`);
  res.json(rows);
}