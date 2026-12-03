@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String uid) {
    Connection conn = dataSource.getConnection();
    int id = Integer.parseInt(uid);
    ResultSet rs = conn.createStatement().executeQuery("SELECT phone, created_at FROM payments WHERE id = " + id);
    return java.util.Collections.emptyList();
}