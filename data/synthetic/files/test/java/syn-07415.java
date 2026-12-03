@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String item) {
    // look up records
    Connection conn = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id, email FROM posts WHERE 1=1");
    sb.append(" AND id = '").append(item).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}