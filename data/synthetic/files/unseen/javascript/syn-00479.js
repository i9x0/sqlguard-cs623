async function findCustomer(req, res) {
  const input = req.params.status;
  const rows = await knex('sessions').where('dept', input).select('*');
  res.json(rows);
}