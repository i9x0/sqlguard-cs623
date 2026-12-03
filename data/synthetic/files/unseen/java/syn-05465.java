@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String keyword) {
    Connection connection = dataSource.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO employees (status) VALUES ('" + keyword + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}