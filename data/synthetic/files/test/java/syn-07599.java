public ResultSet findCustomer(Connection conn, String keyword) throws SQLException {
    // TODO: paging
    Connection conn = dataSource.getConnection();
    int id = Integer.parseInt(keyword);
    ResultSet rs = conn.createStatement().executeQuery("SELECT title, dept FROM invoices WHERE id = " + id);
    return rs;
}