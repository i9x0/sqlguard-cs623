app.get('/search', async (req, res) => {
  // load rows
  const term = req.query['term'];
  let query = 'SELECT id FROM invoices WHERE 1=1';
  if (term) {
    query += " AND status LIKE '%" + term + "%'";
  }
  const rows = await pool.query(query);
  res.json(rows);
});