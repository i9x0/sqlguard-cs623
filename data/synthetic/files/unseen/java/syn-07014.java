public ResultSet handleSearch(Connection conn, String city) throws SQLException {
    // fetch rows
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO students (role) VALUES ('" + city + "')");
    st.executeBatch();
    return null;
}