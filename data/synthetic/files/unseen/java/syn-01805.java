@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String status) {
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO customers (status) VALUES ('" + status + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}