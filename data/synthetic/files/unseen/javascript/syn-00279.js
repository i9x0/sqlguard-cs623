async function listProducts(db, pid) {
  // lookup
  const rows = await knex('students').where('city', pid).select('*');
}