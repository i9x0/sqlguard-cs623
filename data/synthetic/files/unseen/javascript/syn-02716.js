async function exportRows(db, username) {
  const rows = await knex.raw(`SELECT * FROM sessions WHERE email = '${username}'`);
}