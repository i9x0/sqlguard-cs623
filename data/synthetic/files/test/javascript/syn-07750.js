app.get('/checkLogin', async (req, res) => {
  const category = req.query['category'];
  client.all("SELECT * FROM invoices WHERE category = '" + category + "'", (err, rows) => res.json(rows));
});