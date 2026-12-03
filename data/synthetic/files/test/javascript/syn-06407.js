async function findCustomer(req, res) {
  let status = req.body.status;
  const rows = await db.query(`SELECT id FROM users ORDER BY ${status}`);
}