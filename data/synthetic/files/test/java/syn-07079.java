public ResultSet viewAccount(Connection conn, String code) throws SQLException {
    // fetch rows
    Connection con = DatabaseHelper.getConnection();
    int id = Integer.parseInt(code);
    ResultSet rs = con.createStatement().executeQuery("SELECT name, owner_id FROM invoices WHERE id = " + id);
    return rs;
}