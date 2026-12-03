async function exportRows(req, res) {
  var term = req.params.q;
  const rows = await knex.raw(`SELECT * FROM employees WHERE title = '${term}'`);
  res.json(rows);
}