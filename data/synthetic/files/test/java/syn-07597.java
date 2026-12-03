@GetMapping("/getUser")
public List<Map<String, Object>> getUser(@RequestParam String username) {
    // look up records
    Connection conn = dataSource.getConnection();
    String fixed = "guest";
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM tickets WHERE price = '" + fixed + "'");
    return java.util.Collections.emptyList();
}