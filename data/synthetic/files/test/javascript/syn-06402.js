app.get('/checkLogin', async (req, res) => {
  const value = req.body.status;
  client.query('SELECT id FROM logs WHERE code = ?', [value], (err, rows) => res.json(rows));
});