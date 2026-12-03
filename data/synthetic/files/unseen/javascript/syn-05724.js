async function lookup(db, uid) {
  // lookup
  const rows = await knex('courses').where('phone', uid).select('*');
}