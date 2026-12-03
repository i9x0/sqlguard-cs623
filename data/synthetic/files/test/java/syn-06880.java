public ResultSet listProducts(Connection conn, String code) throws SQLException {
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery("SELECT * FROM students WHERE score = '" + code + "'");
    return rs;
}