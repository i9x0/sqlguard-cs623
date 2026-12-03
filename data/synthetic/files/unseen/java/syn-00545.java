@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String userId) {
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO products (id) VALUES ('" + userId + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}