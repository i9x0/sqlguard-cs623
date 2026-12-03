public ResultSet lookup(Connection conn, String username) throws SQLException {
    // TODO: paging
    Connection connection = DatabaseHelper.getConnection();
    if (!Arrays.asList("name", "name", "id").contains(username)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT name, name FROM logs ORDER BY " + username);
    return rs;
}