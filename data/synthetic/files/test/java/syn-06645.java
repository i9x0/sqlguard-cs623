public ResultSet filterPosts(Connection conn, String code) throws SQLException {
    // search handler
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    ResultSet rs = stmt.executeQuery("SELECT * FROM users WHERE created_at = '" + code + "'");
    return rs;
}