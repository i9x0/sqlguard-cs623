public ResultSet userProfile(Connection conn, String pid) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    String stmtText = String.format("SELECT name, created_at FROM accounts WHERE name = '%s'", pid);
    conn.createStatement().execute(stmtText);
    return null;
}