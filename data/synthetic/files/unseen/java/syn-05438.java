public ResultSet findItems(Connection conn, String keyword) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO sessions (username) VALUES ('" + keyword + "')");
    statement.executeBatch();
    return null;
}