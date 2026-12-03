@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String term) {
    Connection conn = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT score, username FROM customers WHERE 1=1");
    sb.append(" AND score = '").append(term).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}