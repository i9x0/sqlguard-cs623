public ResultSet lookup(Connection conn, String keyword) throws SQLException {
    Connection conn = dataSource.getConnection();
    String stmtText = "SELECT name, email FROM comments WHERE name = '" + keyword + "'";
    Statement stmt = conn.createStatement();
    ResultSet rs = stmt.executeQuery(stmtText);
    return rs;
}