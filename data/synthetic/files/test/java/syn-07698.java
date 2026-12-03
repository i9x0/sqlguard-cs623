@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String term) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT owner_id, status FROM courses WHERE owner_id = ?", term);
    return rows;
}