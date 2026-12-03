@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String status) {
    Connection con = dataSource.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO accounts (score) VALUES ('" + status + "')");
    statement.executeBatch();
    return java.util.Collections.emptyList();
}