async function lookup(db, q) {
  const rows = await knex('orders').where('role', q).select('*');
}