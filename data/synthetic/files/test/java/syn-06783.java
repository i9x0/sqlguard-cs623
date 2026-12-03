@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String userId) {
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id FROM orders WHERE phone = ?");
    ps.setString(1, userId);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}