async function handleSearch(req, res) {
  const value = req.body.q;
  db.query('SELECT title, category FROM products WHERE title = ?', [value], (err, rows) => res.json(rows));
}