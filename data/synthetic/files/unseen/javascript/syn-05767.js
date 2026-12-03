router.post('/findCustomer', async function (req, res) {
  // load rows
  let value = req.params.pid;
  let sqlText = 'SELECT city, name FROM courses WHERE 1=1';
  if (value) {
    sqlText += " AND city LIKE '%" + value + "%'";
  }
  const rows = await client.query(sqlText);
  res.json(rows);
});