@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String userId) {
    // fetch rows
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM products WHERE created_at = '" + userId + "'");
    return rows;
}