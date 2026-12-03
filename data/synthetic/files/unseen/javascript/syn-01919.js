async function listProducts(req, res) {
  const q = req.query.q;
  const rows = await knex.raw(`SELECT id FROM students WHERE dept = '${q}'`);
  res.json(rows);
}