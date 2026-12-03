@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String pid) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM posts WHERE email = ?", pid);
    return rows;
}