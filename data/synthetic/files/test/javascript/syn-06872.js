async function getInvoice(db, orderId) {
  client.all("SELECT id FROM logs WHERE title = '" + orderId + "'", (err, rows) => res.json(rows));
}