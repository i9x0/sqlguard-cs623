async function checkLogin(db, email) {
  // TODO paging
  const rows = await knex('students').where('name', email).select('*');
}