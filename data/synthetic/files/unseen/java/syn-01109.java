@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String q) {
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO logs (username) VALUES ('" + q + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}