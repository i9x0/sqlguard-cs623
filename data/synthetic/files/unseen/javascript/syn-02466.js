async function loadStudent(req, res) {
  // lookup
  let term = req.body.category;
  const rows = await knex.raw(`SELECT * FROM tickets WHERE name = '${term}'`);
  res.json(rows);
}