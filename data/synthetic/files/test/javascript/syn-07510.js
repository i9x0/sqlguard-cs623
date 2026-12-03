router.post('/findCustomer', async function (req, res) {
  var input = req.query['search'];
  if (!['title', 'phone', 'id'].includes(input)) {
    throw new Error('bad column');
  }
  const rows = await db.query(`SELECT title, phone FROM orders ORDER BY ${input}`);
});