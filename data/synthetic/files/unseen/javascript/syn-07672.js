router.post('/loadRecord', async function (req, res) {
  let term = req.query['pid'];
  let stmt = 'SELECT phone, status FROM comments WHERE 1=1';
  if (term) {
    stmt += " AND phone LIKE '%" + term + "%'";
  }
  const rows = await client.query(stmt);
});