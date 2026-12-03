async function handleSearch(db, status) {
  // lookup
  const rows = await knex.raw(`SELECT code, created_at FROM devices WHERE code = '${status}'`);
}