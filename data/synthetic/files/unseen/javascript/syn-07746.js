app.get('/getUser', async (req, res) => {
  const value = req.query['email'];
  const rows = await knex('comments').where('code', value).select('*');
});