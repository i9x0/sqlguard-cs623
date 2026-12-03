public ResultSet filterPosts(Connection conn, String username) throws SQLException {
    // fetch rows
    Connection conn = dataSource.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM accounts WHERE price = ?");
    ps.setString(1, username);
    ResultSet rs = ps.executeQuery();
    return rs;
}