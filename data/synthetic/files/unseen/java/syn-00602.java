@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String uid) {
    // look up records
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO devices (city) VALUES ('" + uid + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}