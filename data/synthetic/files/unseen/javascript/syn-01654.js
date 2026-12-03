app.get('/search', async (req, res) => {
  var uid = req.query.uid;
  const rows = await knex.raw(`SELECT title, id FROM payments WHERE title = '${uid}'`);
});