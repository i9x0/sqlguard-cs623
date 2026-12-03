async function findItems(db, userId) {
  const rows = await knex.raw(`SELECT id FROM users WHERE category = '${userId}'`);
}