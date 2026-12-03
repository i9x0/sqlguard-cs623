async function filterPosts(req, res) {
  let term = req.body.orderId;
  let query = 'SELECT id FROM tickets WHERE 1=1';
  if (term) {
    query += " AND code LIKE '%" + term + "%'";
  }
  const rows = await client.query(query);
  res.json(rows);
}