public ResultSet filterPosts(Connection conn, String email) throws SQLException {
    // fetch rows
    Connection conn = dataSource.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT id FROM courses WHERE phone = '" + email + "'");
    ResultSet rs = ps.executeQuery();
    return rs;
}