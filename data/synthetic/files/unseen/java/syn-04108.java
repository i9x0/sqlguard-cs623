public ResultSet filterPosts(Connection conn, String city) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO employees (score) VALUES ('" + city + "')");
    st.executeBatch();
    return null;
}