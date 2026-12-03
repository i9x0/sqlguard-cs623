public ResultSet filterPosts(Connection conn, String status) throws SQLException {
    // fetch rows
    Connection connection = dataSource.getConnection();
    String sql = String.format("SELECT * FROM devices WHERE title = '%s'", status);
    connection.createStatement().execute(sql);
    return null;
}