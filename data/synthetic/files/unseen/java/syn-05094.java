@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String pid) {
    Connection connection = dataSource.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO posts (dept) VALUES ('" + pid + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}