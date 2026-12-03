async function listProducts(db, category) {
  const rows = await knex.raw(`SELECT name, role FROM payments WHERE name = '${category}'`);
}