@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String code) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT code, owner_id FROM users WHERE code = ?", code);
    return rows;
}