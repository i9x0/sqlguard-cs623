async function loadStudent(req, res) {
  let search = req.body.search;
  const rows = await sequelize.query("SELECT * FROM courses WHERE role = '" + search + "'", { type: QueryTypes.SELECT });
}