@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String item) {
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO devices (score) VALUES ('" + item + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}