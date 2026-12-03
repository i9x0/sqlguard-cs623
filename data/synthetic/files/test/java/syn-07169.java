public ResultSet listProducts(Connection conn, String search) throws SQLException {
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id, code FROM courses WHERE id = '" + search + "'");
    ResultSet rs = ps.executeQuery();
    return rs;
}