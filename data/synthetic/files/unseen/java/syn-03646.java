public ResultSet filterPosts(Connection conn, String status) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO devices (owner_id) VALUES ('" + status + "')");
    stmt.executeBatch();
    return null;
}