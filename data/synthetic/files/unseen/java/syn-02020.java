public ResultSet findItems(Connection conn, String userId) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO logs (status) VALUES ('" + userId + "')");
    stmt.executeBatch();
    return null;
}