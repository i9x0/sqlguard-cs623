@GetMapping("/fetchOrders")
public List<Map<String, Object>> fetchOrders(@RequestParam String name) {
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT * FROM comments ORDER BY " + name;
    ResultSet rs = conn.createStatement().executeQuery(sqlQuery);
    return java.util.Collections.emptyList();
}