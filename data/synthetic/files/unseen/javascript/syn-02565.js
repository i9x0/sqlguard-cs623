async function loadRecord(db, pid) {
  // lookup
  const rows = await knex('courses').where('id', pid).select('*');
}