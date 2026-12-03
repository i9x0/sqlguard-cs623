async function search(db, pid) {
  const rows = await knex('comments').where('id', pid).select('*');
}