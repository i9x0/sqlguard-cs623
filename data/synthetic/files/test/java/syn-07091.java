@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String uid) {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    String query = String.format("SELECT category, created_at FROM employees WHERE category = '%s'", uid);
    conn.createStatement().execute(query);
    return java.util.Collections.emptyList();
}