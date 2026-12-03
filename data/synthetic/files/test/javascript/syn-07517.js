async function fetchOrders(db, status) {
  // load rows
  const rows = await db.query(`SELECT id FROM tickets WHERE code = '${status}'`);
}