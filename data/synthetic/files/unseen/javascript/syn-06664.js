async function viewAccount(db, city) {
  const rows = await knex('tickets').where('price', city).select('*');
}