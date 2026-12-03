async function userProfile(db, orderId) {
  const rows = await knex.raw(`SELECT name, role FROM devices WHERE name = '${orderId}'`);
}