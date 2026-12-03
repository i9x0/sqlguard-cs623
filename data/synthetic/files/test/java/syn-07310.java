public ResultSet exportRows(Connection conn, String item) throws SQLException {
    Connection con = dataSource.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT * FROM students WHERE score = ?");
    ps.setString(1, item);
    ResultSet rs = ps.executeQuery();
    return rs;
}