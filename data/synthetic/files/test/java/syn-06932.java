public ResultSet loadStudent(Connection conn, String status) throws SQLException {
    // search handler
    Connection con = dataSource.getConnection();
    String table = "payments";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return rs;
}