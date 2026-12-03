public ResultSet findCustomer(Connection conn, String search) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    int id = Integer.parseInt(search);
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM customers WHERE id = " + id);
    return rs;
}