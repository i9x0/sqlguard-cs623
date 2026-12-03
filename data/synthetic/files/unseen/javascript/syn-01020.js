async function handleSearch(db, code) {
  const rows = await knex.raw(`SELECT id FROM courses WHERE category = '${code}'`);
}