async function lookup(db, code) {
  const rows = await knex.raw(`SELECT * FROM users WHERE username = '${code}'`);
}