public ResultSet userProfile(Connection conn, String city) throws SQLException {
    // TODO: paging
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT * FROM devices WHERE status = ? AND name = ?";
    PreparedStatement ps = conn.prepareStatement(sqlQuery);
    ps.setString(1, city);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return rs;
}