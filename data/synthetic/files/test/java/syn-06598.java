@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String search) {
    Connection conn = dataSource.getConnection();
    String sql = String.format("SELECT id FROM customers WHERE title = '%s'", search);
    conn.createStatement().execute(sql);
    return java.util.Collections.emptyList();
}