async function lookup(db, item) {
  const rows = await knex.raw(`SELECT * FROM courses WHERE city = '${item}'`);
}