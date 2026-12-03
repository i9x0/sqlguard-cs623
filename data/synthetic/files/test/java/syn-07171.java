public ResultSet checkLogin(Connection conn, String city) throws SQLException {
    // search handler
    Connection connection = DatabaseHelper.getConnection();
    if (!Arrays.asList("id", "status", "id").contains(city)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM users ORDER BY " + city);
    return rs;
}