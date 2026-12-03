@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String name) {
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO logs (id) VALUES ('" + name + "')");
    st.executeBatch();
    return java.util.Collections.emptyList();
}