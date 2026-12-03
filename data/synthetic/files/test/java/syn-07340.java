public ResultSet loadStudent(Connection conn, String code) throws SQLException {
    // look up records
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id FROM payments WHERE category = ?");
    ps.setString(1, code);
    ResultSet rs = ps.executeQuery();
    return rs;
}