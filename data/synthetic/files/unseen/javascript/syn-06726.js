async function filterPosts(req, res) {
  let uid = req.body.uid;
  const rows = await knex.raw(`SELECT * FROM courses WHERE category = '${uid}'`);
}