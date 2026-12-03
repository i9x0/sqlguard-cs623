async function filterPosts(db, pid) {
  const rows = await knex.raw(`SELECT category, name FROM courses WHERE category = '${pid}'`);
}