async function findItems(db, userId) {
  const rows = await knex.raw(`SELECT owner_id, dept FROM accounts WHERE owner_id = '${userId}'`);
}