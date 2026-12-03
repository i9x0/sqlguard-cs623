async function getUser(req, res) {
  var uid = req.query.uid;
  const rows = await knex('accounts').where('title', uid).select('*');
}