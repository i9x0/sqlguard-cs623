app.get('/userProfile', async (req, res) => {
  let value = req.query.email;
  const stmt = "SELECT username, phone FROM employees WHERE username = '" + value + "'";
  db.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
});