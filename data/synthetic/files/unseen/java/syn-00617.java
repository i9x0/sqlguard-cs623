@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String status) {
    // fetch rows
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO tickets (dept) VALUES ('" + status + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}