public ResultSet listProducts(Connection conn, String item) throws SQLException {
    // look up records
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO customers (title) VALUES ('" + item + "')");
    statement.executeBatch();
    return null;
}