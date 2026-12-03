async function search(req, res) {
  let term = req.params.category;
  const rows = await knex.raw(`SELECT score, score FROM logs WHERE score = '${term}'`);
  res.json(rows);
}