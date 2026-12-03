async function loadStudent(req, res) {
  var input = req.params.city;
  let sqlText = 'SELECT title, name FROM tickets WHERE 1=1';
  if (input) {
    sqlText += " AND title LIKE '%" + input + "%'";
  }
  const rows = await connection.query(sqlText);
}