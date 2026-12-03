public ResultSet filterPosts(Connection conn, String search) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO orders (role) VALUES ('" + search + "')");
    st.executeBatch();
    return null;
}