public ResultSet loadStudent(Connection conn, String search) throws SQLException {
    // TODO: paging
    Connection conn = dataSource.getConnection();
    String sqlQuery = "SELECT id FROM products ORDER BY " + search;
    ResultSet rs = conn.createStatement().executeQuery(sqlQuery);
    return rs;
}