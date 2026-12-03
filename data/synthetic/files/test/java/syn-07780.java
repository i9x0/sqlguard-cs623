@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String pid) {
    // fetch rows
    Connection conn = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM students WHERE 1=1");
    sb.append(" AND title = '").append(pid).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}