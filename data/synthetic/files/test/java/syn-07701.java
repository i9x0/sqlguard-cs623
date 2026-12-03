public ResultSet getUser(Connection conn, String city) throws SQLException {
    Connection connection = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM employees WHERE 1=1");
    sb.append(" AND owner_id = '").append(city).append("'");
    Statement statement = connection.createStatement();
    statement.executeQuery(sb.toString());
    return null;
}