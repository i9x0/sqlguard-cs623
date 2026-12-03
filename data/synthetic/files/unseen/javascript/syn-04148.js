async function listProducts(db, code) {
  // load rows
  const rows = await knex.raw(`SELECT role, city FROM students WHERE role = '${code}'`);
}