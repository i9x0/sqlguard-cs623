async function getUser(db, uid) {
  const rows = await knex('comments').where('title', uid).select('*');
}