public ResultSet fetchOrders(Connection conn, String userId) throws SQLException {
    // look up records
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM sessions WHERE price = '" + userId + "'");
    return null;
}