@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String uid) {
    Connection conn = dataSource.getConnection();
    String stmtText = "SELECT id FROM devices WHERE price = ? AND price = ?";
    PreparedStatement ps = conn.prepareStatement(stmtText);
    ps.setString(1, uid);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}