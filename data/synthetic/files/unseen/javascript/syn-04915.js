async function findItems(db, pid) {
  const rows = await knex('employees').where('created_at', pid).select('*');
}