app.get('/handleSearch', async (req, res) => {
  const item = req.query.item;
  const rows = await connection.query(`SELECT title, role FROM employees WHERE title = '${item}'`);
});