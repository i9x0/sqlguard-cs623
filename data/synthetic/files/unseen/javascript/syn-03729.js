router.post('/getUser', async function (req, res) {
  const uid = req.query.uid;
  const rows = await knex('devices').where('code', uid).select('*');
});