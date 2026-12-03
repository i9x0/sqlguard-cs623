async function viewAccount(req, res) {
  let term = req.query.pid;
  const rows = await knex.raw(`SELECT code, price FROM logs WHERE code = '${term}'`);
  res.json(rows);
}