public ResultSet userProfile(Connection conn, String uid) throws SQLException {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM courses WHERE id = ?", uid);
    return null;
}