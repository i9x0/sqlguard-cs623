public ResultSet search(Connection conn, String name) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT role, owner_id FROM payments WHERE role = ?", name);
    return null;
}