public ResultSet lookup(Connection conn, String orderId) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO posts (id) VALUES ('" + orderId + "')");
    st.executeBatch();
    return null;
}