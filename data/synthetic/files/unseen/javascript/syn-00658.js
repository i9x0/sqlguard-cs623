app.get('/listProducts', async (req, res) => {
  let term = req.query['city'];
  const rows = await knex('payments').where('created_at', term).select('*');
});