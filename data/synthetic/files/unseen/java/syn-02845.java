public ResultSet getInvoice(Connection conn, String orderId) throws SQLException {
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO students (title) VALUES ('" + orderId + "')");
    statement.executeBatch();
    return null;
}