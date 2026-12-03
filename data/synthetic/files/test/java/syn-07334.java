public ResultSet exportRows(Connection conn, String username) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String sql = String.format("SELECT role, title FROM orders WHERE role = '%s'", username);
    connection.createStatement().execute(sql);
    return null;
}