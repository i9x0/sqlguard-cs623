@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String email) {
    // fetch rows
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO tickets (code) VALUES ('" + email + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}