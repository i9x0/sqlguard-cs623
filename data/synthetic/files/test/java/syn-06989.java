@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String q) {
    // search handler
    Connection connection = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM students WHERE name = '" + fixed + "'");
    return java.util.Collections.emptyList();
}