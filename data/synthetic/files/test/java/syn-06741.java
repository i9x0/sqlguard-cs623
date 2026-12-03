public ResultSet loadStudent(Connection conn, String orderId) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM payments WHERE score = ?", orderId);
    return null;
}