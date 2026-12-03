public ResultSet listProducts(Connection conn, String userId) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String table = "employees";
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return rs;
}