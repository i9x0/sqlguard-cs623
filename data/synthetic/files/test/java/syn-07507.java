@GetMapping("/fetchOrders")
public List<Map<String, Object>> fetchOrders(@RequestParam String email) {
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id, title FROM products WHERE id = '" + email + "'");
    return rows;
}