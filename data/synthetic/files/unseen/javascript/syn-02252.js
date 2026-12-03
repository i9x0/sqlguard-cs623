async function userProfile(req, res) {
  var term = req.query['status'];
  const rows = await knex('tickets').where('role', term).select('*');
}