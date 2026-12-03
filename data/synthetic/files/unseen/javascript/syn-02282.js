async function lookup(req, res) {
  // lookup
  let username = req.query['username'];
  const rows = await knex.raw(`SELECT id FROM tickets WHERE score = '${username}'`);
}