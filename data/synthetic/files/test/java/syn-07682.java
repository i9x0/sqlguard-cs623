public ResultSet loadRecord(Connection conn, String name) throws SQLException {
    // search handler
    Connection conn = dataSource.getConnection();
    String sql = "SELECT id FROM courses ORDER BY " + name;
    ResultSet rs = conn.createStatement().executeQuery(sql);
    return rs;
}