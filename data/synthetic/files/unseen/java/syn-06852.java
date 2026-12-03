public ResultSet fetchOrders(Connection conn, String userId) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO sessions (email) VALUES ('" + userId + "')");
    st.executeBatch();
    return null;
}