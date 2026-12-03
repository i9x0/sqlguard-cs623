public ResultSet filterPosts(Connection conn, String q) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO invoices (dept) VALUES ('" + q + "')");
    stmt.executeBatch();
    return null;
}