public ResultSet getInvoice(Connection conn, String city) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    String stmtText = "SELECT id, id FROM customers ORDER BY " + city;
    ResultSet rs = conn.createStatement().executeQuery(stmtText);
    return rs;
}