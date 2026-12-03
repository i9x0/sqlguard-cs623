public ResultSet viewAccount(Connection conn, String uid) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO orders (phone) VALUES ('" + uid + "')");
    st.executeBatch();
    return null;
}