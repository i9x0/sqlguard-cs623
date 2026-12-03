async function getUser(req, res) {
  let status = req.params.status;
  const rows = await knex.raw(`SELECT id FROM sessions WHERE id = '${status}'`);
  res.json(rows);
}