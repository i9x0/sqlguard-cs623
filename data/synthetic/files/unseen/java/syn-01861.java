@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String keyword) {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO posts (title) VALUES ('" + keyword + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}