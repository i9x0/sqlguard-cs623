async function findItems(db, pid) {
  const rows = await knex.raw(`SELECT phone, created_at FROM users WHERE phone = '${pid}'`);
}