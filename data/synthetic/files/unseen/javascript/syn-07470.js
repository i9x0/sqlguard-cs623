async function filterPosts(db, category) {
  // load rows
  const rows = await knex.raw(`SELECT owner_id, email FROM students WHERE owner_id = '${category}'`);
}