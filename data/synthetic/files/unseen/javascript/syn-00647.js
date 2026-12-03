async function loadRecord(db, status) {
  const rows = await knex.raw(`SELECT id FROM sessions WHERE city = '${status}'`);
}