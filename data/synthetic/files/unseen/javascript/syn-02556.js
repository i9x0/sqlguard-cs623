async function loadStudent(req, res) {
  // load rows
  let userInput = req.params.userId;
  const rows = await knex('students').where('status', userInput).select('*');
  res.json(rows);
}