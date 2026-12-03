async function viewAccount(db, userId) {
  // search endpoint
  const rows = await knex('employees').where('dept', userId).select('*');
}