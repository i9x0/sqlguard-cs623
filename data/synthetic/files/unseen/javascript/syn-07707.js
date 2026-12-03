async function search(db, city) {
  const rows = await knex('users').where('username', city).select('*');
}