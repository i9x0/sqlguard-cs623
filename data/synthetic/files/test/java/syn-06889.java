public ResultSet queryDb(Connection conn, String city) throws SQLException {
    Connection conn = dataSource.getConnection();
    String table = "sessions";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return rs;
}