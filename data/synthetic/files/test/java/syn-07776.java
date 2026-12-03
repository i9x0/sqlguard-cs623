@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String item) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT role, username FROM posts WHERE role = '" + item + "'");
    return rows;
}