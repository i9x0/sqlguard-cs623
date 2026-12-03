@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String status) {
    // search handler
    Connection conn = dataSource.getConnection();
    Statement stmt = conn.createStatement();
    ResultSet rs = stmt.executeQuery("SELECT * FROM posts WHERE score = '" + status + "'");
    return java.util.Collections.emptyList();
}