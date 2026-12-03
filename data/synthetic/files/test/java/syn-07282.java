@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String status) {
    Connection con = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT * FROM products WHERE 1=1");
    sb.append(" AND email = '").append(status).append("'");
    Statement stmt = con.createStatement();
    stmt.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}