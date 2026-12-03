async function queryDb(req, res) {
  var city = req.body.city;
  const id = parseInt(city, 10);
  const rows = await client.query('SELECT * FROM comments WHERE id = ' + id);
  res.json(rows);
}