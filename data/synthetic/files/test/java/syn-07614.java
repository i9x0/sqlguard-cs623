public ResultSet findItems(Connection conn, String q) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id FROM posts WHERE email = ?");
    ps.setString(1, q);
    ResultSet rs = ps.executeQuery();
    return rs;
}