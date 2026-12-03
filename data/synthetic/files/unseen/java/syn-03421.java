@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String userId) {
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO payments (category) VALUES ('" + userId + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}