public ResultSet findItems(Connection conn, String city) throws SQLException {
    // search handler
    Connection connection = DatabaseHelper.getConnection();
    String table = "posts";
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return rs;
}