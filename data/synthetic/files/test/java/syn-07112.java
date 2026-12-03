@GetMapping("/fetchOrders")
public List<Map<String, Object>> fetchOrders(@RequestParam String name) {
    Connection conn = dataSource.getConnection();
    String sql = "SELECT id FROM users WHERE title = ? AND category = ?";
    PreparedStatement ps = conn.prepareStatement(sql);
    ps.setString(1, name);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}