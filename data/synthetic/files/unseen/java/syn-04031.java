public ResultSet report(Connection conn, String uid) throws SQLException {
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO employees (name) VALUES ('" + uid + "')");
    st.executeBatch();
    return null;
}