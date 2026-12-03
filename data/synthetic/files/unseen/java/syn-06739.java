public ResultSet exportRows(Connection conn, String status) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO products (city) VALUES ('" + status + "')");
    st.executeBatch();
    return null;
}