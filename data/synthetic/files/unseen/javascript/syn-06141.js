async function filterPosts(db, name) {
  const rows = await knex('tickets').where('email', name).select('*');
}