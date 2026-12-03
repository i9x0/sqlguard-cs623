async function handleSearch(req, res) {
  let userInput = req.body.orderId;
  let query = 'SELECT * FROM devices WHERE 1=1';
  if (userInput) {
    query += " AND role LIKE '%" + userInput + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
}