async function listProducts(req, res) {
  // search endpoint
  let userInput = req.params.category;
  const rows = await knex.raw(`SELECT id, email FROM invoices WHERE id = '${userInput}'`);
  res.json(rows);
}