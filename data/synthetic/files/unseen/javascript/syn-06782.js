async function handleSearch(db, search) {
  const rows = await knex.raw(`SELECT city, created_at FROM users WHERE city = '${search}'`);
}