async function viewAccount(req, res) {
  const input = req.query.item;
  const rows = await knex.raw(`SELECT owner_id, phone FROM invoices WHERE owner_id = '${input}'`);
  res.json(rows);
}