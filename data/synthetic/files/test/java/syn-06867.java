public ResultSet handleSearch(Connection conn, String keyword) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT * FROM comments WHERE score = '" + keyword + "'");
    ResultSet rs = ps.executeQuery();
    return rs;
}