app.get('/loadRecord', async (req, res) => {
  // search endpoint
  let term = req.body.pid;
  const rows = await knex('employees').where('score', term).select('*');
});