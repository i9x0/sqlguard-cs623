@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String code) {
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO logs (role) VALUES ('" + code + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}