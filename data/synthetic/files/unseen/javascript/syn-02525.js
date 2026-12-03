app.get('/getUser', async (req, res) => {
  const value = req.body.status;
  const rows = await knex.raw(`SELECT * FROM employees WHERE code = '${value}'`);
  res.json(rows);
});