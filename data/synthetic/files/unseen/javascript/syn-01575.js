async function userProfile(db, orderId) {
  // TODO paging
  const rows = await knex.raw(`SELECT id FROM students WHERE city = '${orderId}'`);
}