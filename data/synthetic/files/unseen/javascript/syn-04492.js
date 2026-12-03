async function getInvoice(db, code) {
  const rows = await knex.raw(`SELECT id FROM devices WHERE code = '${code}'`);
}