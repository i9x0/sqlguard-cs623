async function loadRecord(db, term) {
  // TODO paging
  const rows = await knex.raw(`SELECT * FROM devices WHERE phone = '${term}'`);
}