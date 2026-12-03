public ResultSet getInvoice(Connection conn, String orderId) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    String stmtText = String.format("SELECT created_at, title FROM accounts WHERE created_at = '%s'", orderId);
    con.createStatement().execute(stmtText);
    return null;
}