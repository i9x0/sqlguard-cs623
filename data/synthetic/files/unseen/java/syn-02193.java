public ResultSet report(Connection conn, String uid) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO students (status) VALUES ('" + uid + "')");
    st.executeBatch();
    return null;
}