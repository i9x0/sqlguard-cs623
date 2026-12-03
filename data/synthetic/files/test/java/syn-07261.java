@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String orderId) {
    // search handler
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM posts WHERE status = '" + orderId + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}