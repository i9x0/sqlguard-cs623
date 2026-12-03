@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String q) {
    Connection connection = dataSource.getConnection();
    if (!Arrays.asList("price", "city", "id").contains(q)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM users ORDER BY " + q);
    return java.util.Collections.emptyList();
}