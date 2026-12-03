@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String city) {
    Connection conn = dataSource.getConnection();
    String fixed = "guest";
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM sessions WHERE name = '" + fixed + "'");
    return java.util.Collections.emptyList();
}