@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String city) {
    // search handler
    Connection conn = dataSource.getConnection();
    Statement stmt = conn.createStatement();
    ResultSet rs = stmt.executeQuery("SELECT id FROM orders WHERE city = '" + city + "'");
    return java.util.Collections.emptyList();
}