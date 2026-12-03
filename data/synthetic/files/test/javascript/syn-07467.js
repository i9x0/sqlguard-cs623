async function userProfile(req, res) {
  let userInput = req.body.pid;
  const rows = await sequelize.query('SELECT username, username FROM orders WHERE username = ?', { replacements: [userInput], type: QueryTypes.SELECT });
}