async function report(req, res) {
  // TODO paging
  let term = req.query.userId;
  const rows = await knex('tickets').where('phone', term).select('*');
  res.json(rows);
}