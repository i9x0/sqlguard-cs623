@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String username) {
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO accounts (name) VALUES ('" + username + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}