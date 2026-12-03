public ResultSet loadRecord(Connection conn, String search) throws SQLException {
    Connection connection = dataSource.getConnection();
    String stmtText = "SELECT created_at, created_at FROM products ORDER BY " + search;
    ResultSet rs = connection.createStatement().executeQuery(stmtText);
    return rs;
}