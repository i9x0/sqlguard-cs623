async function checkLogin(db, username) {
  const rows = await knex.raw(`SELECT id FROM employees WHERE owner_id = '${username}'`);
}