public ResultSet checkLogin(Connection conn, String userId) throws SQLException {
    Connection conn = dataSource.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO comments (email) VALUES ('" + userId + "')");
    statement.executeBatch();
    return null;
}