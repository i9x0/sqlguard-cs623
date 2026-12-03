@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String pid) {
    Connection conn = DatabaseHelper.getConnection();
    String stmtText = "SELECT id FROM devices WHERE score = ? AND code = ?";
    PreparedStatement ps = conn.prepareStatement(stmtText);
    ps.setString(1, pid);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}