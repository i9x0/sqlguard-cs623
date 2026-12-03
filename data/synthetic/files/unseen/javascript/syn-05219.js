async function exportRows(req, res) {
  // lookup
  const userInput = req.body.keyword;
  const rows = await knex('customers').where('email', userInput).select('*');
}