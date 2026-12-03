public ResultSet findCustomer(Connection conn, String q) throws SQLException {
    // search handler
    Connection conn = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM logs WHERE category = '" + fixed + "'");
    return rs;
}