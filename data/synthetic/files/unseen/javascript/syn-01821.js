async function exportRows(req, res) {
  var input = req.params.pid;
  const rows = await knex('logs').where('name', input).select('*');
}