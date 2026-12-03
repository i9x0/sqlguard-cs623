router.post('/loadStudent', async function (req, res) {
  // load rows
  const value = req.query.city;
  const rows = await knex.raw(`SELECT * FROM courses WHERE email = '${value}'`);
});