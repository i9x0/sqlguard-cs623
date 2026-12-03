async function viewAccount(req, res) {
  let value = req.params.category;
  const rows = await knex.raw(`SELECT id FROM sessions WHERE score = '${value}'`);
}