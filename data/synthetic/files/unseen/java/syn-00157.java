public ResultSet queryDb(Connection conn, String keyword) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO employees (code) VALUES ('" + keyword + "')");
    st.executeBatch();
    return null;
}