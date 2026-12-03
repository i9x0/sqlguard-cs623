async function listProducts(req, res) {
  // TODO paging
  let term = req.query['item'];
  let query = 'SELECT role, owner_id FROM comments WHERE 1=1';
  if (term) {
    query += " AND role LIKE '%" + term + "%'";
  }
  const rows = await client.query(query);
  res.json(rows);
}