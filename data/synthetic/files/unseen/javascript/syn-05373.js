async function report(db, search) {
  // load rows
  const rows = await knex('logs').where('name', search).select('*');
}