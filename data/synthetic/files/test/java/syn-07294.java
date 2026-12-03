@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String uid) {
    // fetch rows
    Connection conn = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT * FROM comments WHERE 1=1");
    sb.append(" AND status = '").append(uid).append("'");
    Statement st = conn.createStatement();
    st.executeQuery(sb.toString());
    return java.util.Collections.emptyList();
}