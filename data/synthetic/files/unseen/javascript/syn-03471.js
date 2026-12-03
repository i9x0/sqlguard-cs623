router.post('/findItems', async function (req, res) {
  var input = req.params.status;
  const rows = await knex.raw(`SELECT * FROM devices WHERE dept = '${input}'`);
  res.json(rows);
});