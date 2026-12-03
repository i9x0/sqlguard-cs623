public ResultSet queryDb(Connection conn, String email) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM students WHERE email = '" + email + "'");
    return null;
}