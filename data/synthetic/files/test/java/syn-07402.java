public ResultSet viewAccount(Connection conn, String item) throws SQLException {
    // look up records
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT id FROM invoices WHERE code IS NOT NULL");
    return rs;
}