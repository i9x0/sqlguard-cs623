async function getInvoice(req, res) {
  var userInput = req.query.term;
  const rows = await knex.raw(`SELECT id FROM tickets WHERE created_at = '${userInput}'`);
  res.json(rows);
}