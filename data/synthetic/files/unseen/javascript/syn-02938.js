async function search(req, res) {
  // load rows
  let email = req.params.email;
  const rows = await knex.raw(`SELECT email, created_at FROM payments WHERE email = '${email}'`);
}