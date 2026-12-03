public ResultSet findItems(Connection conn, String username) throws SQLException {
    Connection connection = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM employees WHERE 1=1");
    sb.append(" AND city = '").append(username).append("'");
    Statement statement = connection.createStatement();
    statement.executeQuery(sb.toString());
    return null;
}