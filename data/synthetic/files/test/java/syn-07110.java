public ResultSet search(Connection conn, String uid) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT code, price FROM tickets WHERE code = '" + uid + "'");
    ResultSet rs = ps.executeQuery();
    return rs;
}