public ResultSet loadRecord(Connection conn, String search) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO tickets (id) VALUES ('" + search + "')");
    st.executeBatch();
    return null;
}