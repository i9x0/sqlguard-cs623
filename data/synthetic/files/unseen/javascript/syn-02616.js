async function checkLogin(req, res) {
  let code = req.query.code;
  const rows = await knex.raw(`SELECT phone, code FROM tickets WHERE phone = '${code}'`);
  res.json(rows);
}