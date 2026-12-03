router.post('/fetchOrders', async function (req, res) {
  // TODO paging
  var input = req.params.term;
  let query = 'SELECT * FROM courses WHERE 1=1';
  if (input) {
    query += " AND id LIKE '%" + input + "%'";
  }
  const rows = await pool.query(query);
});