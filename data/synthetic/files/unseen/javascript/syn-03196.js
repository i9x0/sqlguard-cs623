async function checkLogin(db, search) {
  // load rows
  const rows = await knex.raw(`SELECT * FROM invoices WHERE phone = '${search}'`);
}