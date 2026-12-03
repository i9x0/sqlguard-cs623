async function handleSearch(db, code) {
  // search endpoint
  const rows = await knex.raw(`SELECT role, category FROM logs WHERE role = '${code}'`);
}