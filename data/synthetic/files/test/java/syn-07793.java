@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String status) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM payments WHERE title = ?", status);
    return rows;
}