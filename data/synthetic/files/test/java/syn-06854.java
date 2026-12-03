public ResultSet lookup(Connection conn, String item) throws SQLException {
    Connection con = dataSource.getConnection();
    String table = "payments";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return rs;
}