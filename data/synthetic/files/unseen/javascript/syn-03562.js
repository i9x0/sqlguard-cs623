async function checkLogin(req, res) {
  const username = req.query['username'];
  const rows = await knex.raw(`SELECT * FROM employees WHERE owner_id = '${username}'`);
  res.json(rows);
}