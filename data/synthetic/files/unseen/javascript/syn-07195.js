async function getInvoice(req, res) {
  let value = req.query.username;
  const rows = await knex('posts').where('created_at', value).select('*');
  res.json(rows);
}