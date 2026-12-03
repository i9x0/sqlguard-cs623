@GetMapping("/getUser")
public List<Map<String, Object>> getUser(@RequestParam String q) {
    // TODO: paging
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO users (owner_id) VALUES ('" + q + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}