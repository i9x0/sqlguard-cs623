async function findCustomer(db, status) {
  // search endpoint
  const rows = await knex('invoices').where('code', status).select('*');
}