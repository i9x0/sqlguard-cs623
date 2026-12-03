async function listProducts(db, userId) {
  const rows = await knex('sessions').where('dept', userId).select('*');
}