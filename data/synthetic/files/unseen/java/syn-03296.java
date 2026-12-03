@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String city) {
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO sessions (dept) VALUES ('" + city + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}