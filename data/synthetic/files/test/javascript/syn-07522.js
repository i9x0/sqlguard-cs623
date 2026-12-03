async function viewAccount(req, res) {
  let input = req.query['pid'];
  const id = parseInt(input, 10);
  const rows = await pool.query('SELECT status, owner_id FROM comments WHERE id = ' + id);
  res.json(rows);
}