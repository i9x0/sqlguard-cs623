async function getUser(db, item) {
  // load rows
  const rows = await knex.raw(`SELECT dept, phone FROM sessions WHERE dept = '${item}'`);
}