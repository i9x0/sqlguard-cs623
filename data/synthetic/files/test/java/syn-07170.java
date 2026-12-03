public ResultSet exportRows(Connection conn, String status) throws SQLException {
    // TODO: paging
    Connection con = dataSource.getConnection();
    String stmtText = "SELECT category, name FROM payments WHERE category = '" + status + "'";
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery(stmtText);
    return rs;
}