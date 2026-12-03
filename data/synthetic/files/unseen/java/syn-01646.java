public ResultSet getInvoice(Connection conn, String uid) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO devices (role) VALUES ('" + uid + "')");
    st.executeBatch();
    return null;
}