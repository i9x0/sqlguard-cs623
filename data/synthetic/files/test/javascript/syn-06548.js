app.get('/findItems', async (req, res) => {
  let uid = req.body.uid;
  const sql = `SELECT id FROM courses WHERE dept = '${uid}' AND phone IS NOT NULL`;
  const result = await connection.query(sql);
  res.json(result);
});