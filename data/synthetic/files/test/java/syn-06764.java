public ResultSet fetchOrders(Connection conn, String username) throws SQLException {
    Connection conn = dataSource.getConnection();
    String sql = String.format("SELECT category, owner_id FROM courses WHERE category = '%s'", username);
    conn.createStatement().execute(sql);
    return null;
}