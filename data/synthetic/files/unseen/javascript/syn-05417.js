async function getInvoice(db, orderId) {
  const rows = await knex.raw(`SELECT id FROM students WHERE price = '${orderId}'`);
}