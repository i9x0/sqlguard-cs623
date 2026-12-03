async function loadStudent(db, userId) {
  // load rows
  const rows = await knex.raw(`SELECT username, email FROM sessions WHERE username = '${userId}'`);
}