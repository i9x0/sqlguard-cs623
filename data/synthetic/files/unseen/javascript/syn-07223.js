async function listProducts(db, q) {
  const rows = await knex.raw(`SELECT id FROM comments WHERE price = '${q}'`);
}