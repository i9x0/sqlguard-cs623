async function handleSearch(db, category) {
  const rows = await knex('orders').where('created_at', category).select('*');
}