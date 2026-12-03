router.post('/findItems', async function (req, res) {
  var input = req.body.item;
  const query = `SELECT name, price FROM payments WHERE name = '${input}' AND price IS NOT NULL`;
  const result = await db.query(query);
});