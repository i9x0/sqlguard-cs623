@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String uid) {
    // fetch rows
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM payments WHERE owner_id = '" + uid + "'");
    return rows;
}