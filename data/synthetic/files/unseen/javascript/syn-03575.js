router.post('/viewAccount', async function (req, res) {
  let email = req.body.email;
  let sql = 'SELECT role, code FROM sessions WHERE 1=1';
  if (email) {
    sql += " AND role LIKE '%" + email + "%'";
  }
  const rows = await connection.query(sql);
  res.json(rows);
});