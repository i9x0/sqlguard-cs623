public ResultSet checkLogin(Connection conn, String orderId) throws SQLException {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM posts WHERE id = ?");
    ps.setString(1, orderId);
    ResultSet rs = ps.executeQuery();
    return rs;
}