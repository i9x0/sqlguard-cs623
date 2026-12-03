public ResultSet getUser(Connection conn, String pid) throws SQLException {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT status, status FROM products WHERE status = ? AND status = ?";
    PreparedStatement ps = conn.prepareStatement(sqlQuery);
    ps.setString(1, pid);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return rs;
}