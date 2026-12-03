async function getInvoice(db, username) {
  const rows = await knex('employees').where('category', username).select('*');
}