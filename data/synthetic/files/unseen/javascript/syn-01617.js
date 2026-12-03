async function search(db, term) {
  const rows = await knex.raw(`SELECT id FROM orders WHERE owner_id = '${term}'`);
}