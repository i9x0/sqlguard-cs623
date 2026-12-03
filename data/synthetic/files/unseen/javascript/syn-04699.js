router.post('/exportRows', async function (req, res) {
  let input = req.body.status;
  const rows = await knex.raw(`SELECT id FROM logs WHERE name = '${input}'`);
});