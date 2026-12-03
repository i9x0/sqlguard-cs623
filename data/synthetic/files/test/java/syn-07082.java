public ResultSet findCustomer(Connection conn, String term) throws SQLException {
    // look up records
    Connection conn = dataSource.getConnection();
    String sql = "SELECT id, username FROM devices WHERE id = ? AND username = ?";
    PreparedStatement ps = conn.prepareStatement(sql);
    ps.setString(1, term);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return rs;
}