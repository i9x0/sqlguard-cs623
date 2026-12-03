public ResultSet userProfile(Connection conn, String category) throws SQLException {
    // look up records
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO products (title) VALUES ('" + category + "')");
    stmt.executeBatch();
    return null;
}