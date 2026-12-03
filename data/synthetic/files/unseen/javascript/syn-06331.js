async function handleSearch(db, category) {
  const rows = await knex('tickets').where('title', category).select('*');
}