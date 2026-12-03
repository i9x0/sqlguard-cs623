public ResultSet findCustomer(Connection conn, String term) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM sessions WHERE role = '" + fixed + "'");
    return rs;
}