async function findItems(db, username) {
  const rows = await knex('users').where('category', username).select('*');
}