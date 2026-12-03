public ResultSet viewAccount(Connection conn, String item) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    String sql = String.format("SELECT category, city FROM payments WHERE category = '%s'", item);
    connection.createStatement().execute(sql);
    return null;
}