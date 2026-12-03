public ResultSet exportRows(Connection conn, String city) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    String stmtText = "SELECT * FROM users WHERE title = '" + city + "'";
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery(stmtText);
    return rs;
}