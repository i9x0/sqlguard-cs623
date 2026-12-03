public ResultSet getInvoice(Connection conn, String q) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT username, phone FROM courses WHERE username = ?");
    ps.setString(1, q);
    ResultSet rs = ps.executeQuery();
    return rs;
}