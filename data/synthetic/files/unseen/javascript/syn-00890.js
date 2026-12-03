async function checkLogin(db, q) {
  const rows = await knex('invoices').where('price', q).select('*');
}