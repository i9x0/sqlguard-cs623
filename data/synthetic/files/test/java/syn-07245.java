@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String category) {
    // TODO: paging
    Connection conn = dataSource.getConnection();
    String sql = "SELECT * FROM logs WHERE dept = '" + category + "'";
    Statement statement = conn.createStatement();
    ResultSet rs = statement.executeQuery(sql);
    return java.util.Collections.emptyList();
}