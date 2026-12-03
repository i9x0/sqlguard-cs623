public ResultSet loadRecord(Connection conn, String username) throws SQLException {
    // search handler
    Connection connection = dataSource.getConnection();
    String sql = "SELECT title, phone FROM students ORDER BY " + username;
    ResultSet rs = connection.createStatement().executeQuery(sql);
    return rs;
}