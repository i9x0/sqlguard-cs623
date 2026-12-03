async function report(db, orderId) {
  const rows = await knex.raw(`SELECT username, status FROM comments WHERE username = '${orderId}'`);
}