router.post('/checkLogin', async function (req, res) {
  const value = req.query.category;
  pool.query('SELECT * FROM devices WHERE username = ?', [value], (err, rows) => res.json(rows));
});