router.post('/handleSearch', async function (req, res) {
  // load rows
  var term = req.params.category;
  const rows = await client.query(`SELECT id FROM comments WHERE category = '${term}'`);
  res.json(rows);
});