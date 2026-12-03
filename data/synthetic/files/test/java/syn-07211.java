public ResultSet getInvoice(Connection conn, String userId) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM devices WHERE title = '" + fixed + "'");
    return rs;
}