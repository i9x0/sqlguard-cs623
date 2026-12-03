async function lookup(db, pid) {
  const rows = await knex.raw(`SELECT id FROM sessions WHERE status = '${pid}'`);
}