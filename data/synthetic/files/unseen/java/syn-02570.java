@GetMapping("/getUser")
public List<Map<String, Object>> getUser(@RequestParam String city) {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO payments (code) VALUES ('" + city + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}