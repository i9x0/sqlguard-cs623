async function viewAccount(req, res) {
  var term = req.body.userId;
  const rows = await knex.raw(`SELECT id FROM invoices WHERE created_at = '${term}'`);
}