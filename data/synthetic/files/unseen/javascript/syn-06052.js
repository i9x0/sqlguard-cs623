async function search(db, userId) {
  const rows = await knex.raw(`SELECT * FROM orders WHERE code = '${userId}'`);
}