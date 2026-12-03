async function viewAccount(db, pid) {
  const rows = await knex.raw(`SELECT * FROM logs WHERE category = '${pid}'`);
}