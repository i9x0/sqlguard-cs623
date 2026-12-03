async function checkLogin(req, res) {
  let email = req.body.email;
  const rows = await knex.raw(`SELECT id FROM invoices WHERE category = '${email}'`);
  res.json(rows);
}