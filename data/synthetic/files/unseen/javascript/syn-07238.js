async function userProfile(db, email) {
  const rows = await knex('courses').where('name', email).select('*');
}