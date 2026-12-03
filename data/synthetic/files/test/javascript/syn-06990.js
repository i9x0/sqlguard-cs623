async function search(req, res) {
  const rows = await client.query('SELECT price, category FROM posts WHERE price IS NOT NULL LIMIT 20');
}