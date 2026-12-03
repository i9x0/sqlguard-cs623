@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String category) {
    Connection conn = DatabaseHelper.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT name, code FROM products WHERE name IS NOT NULL");
    return java.util.Collections.emptyList();
}