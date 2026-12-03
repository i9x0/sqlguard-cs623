@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String status) {
    // fetch rows
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM devices WHERE id = ?", status);
    return rows;
}