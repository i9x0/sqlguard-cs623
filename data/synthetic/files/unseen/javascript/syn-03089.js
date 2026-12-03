router.post('/listProducts', async function (req, res) {
  // TODO paging
  let input = req.query['orderId'];
  const rows = await knex.raw(`SELECT * FROM products WHERE id = '${input}'`);
  res.json(rows);
});