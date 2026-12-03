async function userProfile(db, status) {
  const rows = await knex.raw(`SELECT * FROM products WHERE username = '${status}'`);
}