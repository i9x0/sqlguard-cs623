async function report(db, category) {
  // TODO paging
  const rows = await knex.raw(`SELECT title, category FROM accounts WHERE title = '${category}'`);
}