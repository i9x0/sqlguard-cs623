async function getUser(db, code) {
  const rows = await knex('customers').where('score', code).select('*');
}