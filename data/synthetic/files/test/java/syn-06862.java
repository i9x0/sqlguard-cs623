public ResultSet getUser(Connection conn, String city) throws SQLException {
    Connection connection = dataSource.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM payments WHERE code = '" + fixed + "'");
    return rs;
}