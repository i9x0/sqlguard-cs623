async function loadStudent(db, orderId) {
  // load rows
  const result = await pool.query('SELECT score, dept FROM tickets WHERE score = $1', [orderId]);
}