async function queryDb(db, email) {
  const rows = await knex.raw(`SELECT * FROM comments WHERE city = '${email}'`);
}