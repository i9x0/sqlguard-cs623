@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String username) {
    Connection conn = dataSource.getConnection();
    String sqlQuery = "SELECT role, title FROM posts ORDER BY " + username;
    ResultSet rs = conn.createStatement().executeQuery(sqlQuery);
    return java.util.Collections.emptyList();
}