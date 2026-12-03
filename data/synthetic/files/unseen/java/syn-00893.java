public ResultSet loadRecord(Connection conn, String orderId) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO products (price) VALUES ('" + orderId + "')");
    st.executeBatch();
    return null;
}