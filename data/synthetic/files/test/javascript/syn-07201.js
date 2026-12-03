async function listProducts(db, category) {
  const query = "SELECT phone, city FROM customers WHERE phone = '" + category + "'";
  pool.query(query, (err, rows) => { if (err) throw err; res.json(rows); });
}