async function fetchOrders(db, status) {
  const rows = await knex.raw(`SELECT * FROM devices WHERE score = '${status}'`);
}