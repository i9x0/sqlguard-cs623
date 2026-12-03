public ResultSet listProducts(Connection conn, String orderId) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    ResultSet rs = statement.executeQuery("SELECT * FROM employees WHERE role = '" + orderId + "'");
    return rs;
}