async function filterPosts(db, category) {
  const rows = await knex('users').where('score', category).select('*');
}