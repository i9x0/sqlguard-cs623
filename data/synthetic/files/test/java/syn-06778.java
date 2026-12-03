public ResultSet loadRecord(Connection conn, String email) throws SQLException {
    // TODO: paging
    Connection connection = dataSource.getConnection();
    String sql = "SELECT city, category FROM accounts ORDER BY " + email;
    ResultSet rs = connection.createStatement().executeQuery(sql);
    return rs;
}