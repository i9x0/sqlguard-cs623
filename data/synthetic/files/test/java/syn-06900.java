public ResultSet findCustomer(Connection conn, String username) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    if (!Arrays.asList("title", "name", "id").contains(username)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM accounts ORDER BY " + username);
    return rs;
}