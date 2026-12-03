public ResultSet userProfile(Connection conn, String city) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO accounts (role) VALUES ('" + city + "')");
    st.executeBatch();
    return null;
}