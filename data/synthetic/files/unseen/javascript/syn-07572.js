async function loadStudent(req, res) {
  const search = req.body.search;
  const rows = await knex.raw(`SELECT * FROM courses WHERE username = '${search}'`);
}