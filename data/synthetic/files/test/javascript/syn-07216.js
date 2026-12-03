app.get('/search', async (req, res) => {
  const keyword = req.query.keyword;
  const rows = await db.query(`SELECT id FROM students WHERE category = '${keyword}'`);
  res.json(rows);
});