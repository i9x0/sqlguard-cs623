public ResultSet filterPosts(Connection conn, String uid) throws SQLException {
    Connection conn = dataSource.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM comments WHERE status = ?");
    ps.setString(1, uid);
    ResultSet rs = ps.executeQuery();
    return rs;
}