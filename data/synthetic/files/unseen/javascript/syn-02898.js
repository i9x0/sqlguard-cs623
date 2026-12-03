app.get('/viewAccount', async (req, res) => {
  let input = req.params.userId;
  const rows = await knex.raw(`SELECT * FROM products WHERE code = '${input}'`);
  res.json(rows);
});