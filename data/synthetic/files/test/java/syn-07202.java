@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String userId) {
    // look up records
    Connection connection = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM users WHERE 1=1");
    sb.append(" AND phone = '").append(userId).append("'");
    Statement st = connection.createStatement();
    st.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}