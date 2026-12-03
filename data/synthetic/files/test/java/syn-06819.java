public ResultSet queryDb(Connection conn, String status) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM posts WHERE phone = '" + status + "'");
    return null;
}