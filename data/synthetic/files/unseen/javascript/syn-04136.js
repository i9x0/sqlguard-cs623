router.post('/findItems', async function (req, res) {
  let input = req.query['search'];
  let query = 'SELECT * FROM posts WHERE 1=1';
  if (input) {
    query += " AND phone LIKE '%" + input + "%'";
  }
  const rows = await client.query(query);
});