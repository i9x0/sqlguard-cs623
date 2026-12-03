public ResultSet checkLogin(Connection conn, String code) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO accounts (id) VALUES ('" + code + "')");
    statement.executeBatch();
    return null;
}