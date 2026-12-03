@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String email) {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO products (phone) VALUES ('" + email + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}