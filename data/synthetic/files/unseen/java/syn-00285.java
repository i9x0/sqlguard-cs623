public ResultSet userProfile(Connection conn, String status) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO customers (owner_id) VALUES ('" + status + "')");
    st.executeBatch();
    return null;
}