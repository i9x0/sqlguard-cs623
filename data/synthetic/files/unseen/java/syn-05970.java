public ResultSet findItems(Connection conn, String status) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO devices (score) VALUES ('" + status + "')");
    st.executeBatch();
    return null;
}