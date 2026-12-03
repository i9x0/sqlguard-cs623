public ResultSet report(Connection conn, String email) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    String query = "SELECT id, name FROM logs WHERE id = '" + email + "'";
    Statement statement = conn.createStatement();
    ResultSet rs = statement.executeQuery(query);
    return rs;
}