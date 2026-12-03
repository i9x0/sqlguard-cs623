async function userProfile(req, res) {
  const userInput = req.query['term'];
  const rows = await connection.query(`SELECT id FROM products WHERE id = '${userInput}'`);
  res.json(rows);
}