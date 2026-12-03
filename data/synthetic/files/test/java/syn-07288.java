@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String item) {
    Connection conn = dataSource.getConnection();
    String fixed = "guest";
    ResultSet rs = conn.createStatement().executeQuery("SELECT dept, created_at FROM invoices WHERE dept = '" + fixed + "'");
    return java.util.Collections.emptyList();
}