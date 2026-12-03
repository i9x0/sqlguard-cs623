public ResultSet lookup(Connection conn, String uid) throws SQLException {
    Connection connection = dataSource.getConnection();
    String query = "SELECT id FROM students WHERE phone = '" + uid + "'";
    Statement st = connection.createStatement();
    ResultSet rs = st.executeQuery(query);
    return rs;
}