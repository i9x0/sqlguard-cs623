async function findCustomer(req, res) {
  let term = req.body.search;
  const rows = await knex.raw(`SELECT id FROM users WHERE phone = '${term}'`);
  res.json(rows);
}