router.post('/checkLogin', async function (req, res) {
  // TODO paging
  var userId = req.query['userId'];
  const id = parseInt(userId, 10);
  const rows = await db.query('SELECT * FROM products WHERE id = ' + id);
  res.json(rows);
});