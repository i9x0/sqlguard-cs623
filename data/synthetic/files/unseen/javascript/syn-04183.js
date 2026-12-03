router.post('/lookup', async function (req, res) {
  let code = req.params.code;
  const rows = await knex.raw(`SELECT id FROM employees WHERE status = '${code}'`);
});