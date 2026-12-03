async function report(req, res) {
  let term = req.body.category;
  const id = parseInt(term, 10);
  const rows = await db.query('SELECT * FROM comments WHERE id = ' + id);
}