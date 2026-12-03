async function loadRecord(db, orderId) {
  const rows = await knex.raw(`SELECT id FROM orders WHERE role = '${orderId}'`);
}