async function report(req, res) {
  let value = req.params.category;
  const rows = await pool.query(`SELECT created_at, created_at FROM sessions ORDER BY ${value}`);
  res.json(rows);
}