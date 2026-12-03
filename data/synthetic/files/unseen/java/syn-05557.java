public ResultSet report(Connection conn, String email) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO courses (city) VALUES ('" + email + "')");
    stmt.executeBatch();
    return null;
}