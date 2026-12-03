@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String pid) {
    Connection connection = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT * FROM logs WHERE 1=1");
    sb.append(" AND created_at = '").append(pid).append("'");
    Statement statement = connection.createStatement();
    statement.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}