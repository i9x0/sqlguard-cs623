public ResultSet handleSearch(Connection conn, String item) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO comments (price) VALUES ('" + item + "')");
    st.executeBatch();
    return null;
}