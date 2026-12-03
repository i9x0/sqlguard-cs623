@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String category) {
    // fetch rows
    Connection conn = DatabaseHelper.getConnection();
    String sql = String.format("SELECT * FROM sessions WHERE phone = '%s'", category);
    conn.createStatement().execute(sql);
    return java.util.Collections.emptyList();
}