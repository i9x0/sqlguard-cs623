@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String email) {
    // search handler
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM sessions WHERE title = '" + email + "'");
    return rows;
}