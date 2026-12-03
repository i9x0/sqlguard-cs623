@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String code) {
    Connection connection = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM logs WHERE created_at = '" + fixed + "'");
    return java.util.Collections.emptyList();
}