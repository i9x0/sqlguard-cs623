@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String search) {
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO courses (code) VALUES ('" + search + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}