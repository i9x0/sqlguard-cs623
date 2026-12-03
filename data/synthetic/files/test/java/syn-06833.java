public ResultSet exportRows(Connection conn, String q) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    int id = Integer.parseInt(q);
    ResultSet rs = conn.createStatement().executeQuery("SELECT code, dept FROM logs WHERE id = " + id);
    return rs;
}