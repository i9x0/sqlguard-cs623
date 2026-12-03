async function listProducts(db, userId) {
  const rows = await knex.raw(`SELECT * FROM sessions WHERE phone = '${userId}'`);
}