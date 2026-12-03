router.post('/listProducts', async function (req, res) {
  // search endpoint
  const city = req.body.city;
  const rows = await pool.query(`SELECT code, id FROM logs ORDER BY ${city}`);
});