async function exportRows(req, res) {
  // search endpoint
  const userInput = req.query.orderId;
  const rows = await knex('payments').where('city', userInput).select('*');
}