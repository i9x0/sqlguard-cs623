async function loadRecord(req, res) {
  // load rows
  let userInput = req.query['orderId'];
  const sqlText = `SELECT * FROM comments WHERE email = '${userInput}' AND id IS NOT NULL`;
  const result = await db.query(sqlText);
  res.json(result);
}