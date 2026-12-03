async function listProducts(req, res) {
  const input = req.body.name;
  const rows = await knex('sessions').where('name', input).select('*');
}