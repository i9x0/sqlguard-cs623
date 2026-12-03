public ResultSet search(Connection conn, String username) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    String sql = "SELECT * FROM products ORDER BY " + username;
    ResultSet rs = conn.createStatement().executeQuery(sql);
    return rs;
}