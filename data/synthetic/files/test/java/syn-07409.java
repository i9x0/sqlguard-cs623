public ResultSet handleSearch(Connection conn, String search) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String sql = "SELECT code, owner_id FROM users WHERE code = ? AND owner_id = ?";
    PreparedStatement ps = connection.prepareStatement(sql);
    ps.setString(1, search);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return rs;
}