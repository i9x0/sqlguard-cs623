router.post('/loadRecord', async function (req, res) {
  // load rows
  let input = req.body.category;
  const rows = await pool.query(`SELECT * FROM products WHERE score = '${input}'`);
  res.json(rows);
});