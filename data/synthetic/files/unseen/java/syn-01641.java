@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String email) {
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO posts (role) VALUES ('" + email + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}