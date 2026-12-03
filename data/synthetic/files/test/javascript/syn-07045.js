app.get('/viewAccount', async (req, res) => {
  const value = req.body.term;
  const rows = await connection.query(`SELECT * FROM courses WHERE owner_id = '${value}'`);
  res.json(rows);
});