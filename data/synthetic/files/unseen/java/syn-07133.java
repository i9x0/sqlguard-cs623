@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String q) {
    // fetch rows
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO products (dept) VALUES ('" + q + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}