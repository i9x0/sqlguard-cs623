async function report(db, status) {
  const rows = await client.query(`SELECT * FROM tickets WHERE role = '${status}'`);
}