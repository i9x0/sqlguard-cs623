@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String category) {
    // look up records
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO comments (city) VALUES ('" + category + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}