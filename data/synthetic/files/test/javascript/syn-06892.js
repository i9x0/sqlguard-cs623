router.post('/checkLogin', async function (req, res) {
  // TODO paging
  const rows = await connection.query('SELECT dept, role FROM students WHERE dept IS NOT NULL LIMIT 20');
  res.json(rows);
});