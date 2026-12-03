public ResultSet lookup(Connection conn, String name) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM comments WHERE category = '" + name + "'");
    return null;
}