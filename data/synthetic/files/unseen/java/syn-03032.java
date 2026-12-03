public ResultSet loadRecord(Connection conn, String pid) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO tickets (username) VALUES ('" + pid + "')");
    statement.executeBatch();
    return null;
}