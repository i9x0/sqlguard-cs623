async function loadStudent(req, res) {
  var userInput = req.body.pid;
  const result = await connection.query('SELECT title, status FROM products WHERE title = $1', [userInput]);
  res.json(result);
}