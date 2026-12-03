public ResultSet getInvoice(Connection conn, String orderId) throws SQLException {
    // TODO: paging
    Connection conn = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM employees WHERE 1=1");
    sb.append(" AND city = '").append(orderId).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    return null;
}