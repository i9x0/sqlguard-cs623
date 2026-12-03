async function userProfile(req, res) {
  const input = req.params.code;
  const rows = await knex.raw(`SELECT id FROM posts WHERE name = '${input}'`);
  res.json(rows);
}