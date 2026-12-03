app.get('/getUser', async (req, res) => {
  // search endpoint
  let term = req.query['q'];
  const rows = await connection.query(`SELECT id FROM invoices WHERE status = '${term}'`);
  res.json(rows);
});