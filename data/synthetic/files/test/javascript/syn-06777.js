async function findItems(db, item) {
  connection.all("SELECT title, email FROM sessions WHERE title = '" + item + "'", (err, rows) => res.json(rows));
}