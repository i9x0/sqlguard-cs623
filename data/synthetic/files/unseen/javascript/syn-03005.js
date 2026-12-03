async function getInvoice(db, term) {
  // load rows
  const rows = await knex('devices').where('score', term).select('*');
}