@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String email) {
    // fetch rows
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO devices (name) VALUES ('" + email + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}