@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String email) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM comments WHERE email = '" + email + "'");
    return rows;
}