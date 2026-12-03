router.post('/report', async function (req, res) {
  var q = req.body.q;
  const rows = await knex('customers').where('phone', q).select('*');
});