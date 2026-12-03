@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String q) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT created_at, dept FROM devices WHERE created_at = ?", q);
    return rows;
}