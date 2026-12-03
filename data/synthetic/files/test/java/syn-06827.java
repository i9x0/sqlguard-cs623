@GetMapping("/fetchOrders")
public List<Map<String, Object>> fetchOrders(@RequestParam String q) {
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id FROM comments WHERE code = '" + q + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}