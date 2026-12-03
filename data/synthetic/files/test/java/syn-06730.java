public ResultSet viewAccount(Connection conn, String username) throws SQLException {
    // fetch rows
    Connection connection = dataSource.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT score, title FROM accounts WHERE score = '" + fixed + "'");
    return rs;
}