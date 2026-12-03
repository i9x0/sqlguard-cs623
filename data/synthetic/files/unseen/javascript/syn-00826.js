async function findItems(req, res) {
  // load rows
  var status = req.body.status;
  const rows = await knex('comments').where('city', status).select('*');
}