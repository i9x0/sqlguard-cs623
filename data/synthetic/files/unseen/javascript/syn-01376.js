async function queryDb(db, item) {
  const rows = await knex('logs').where('email', item).select('*');
}