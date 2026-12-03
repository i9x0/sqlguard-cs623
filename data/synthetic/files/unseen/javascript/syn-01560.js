async function loadStudent(db, q) {
  // load rows
  const rows = await knex('posts').where('username', q).select('*');
}