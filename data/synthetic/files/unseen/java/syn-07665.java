public ResultSet getInvoice(Connection conn, String q) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO users (name) VALUES ('" + q + "')");
    st.executeBatch();
    return null;
}