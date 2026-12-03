@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String city) {
    Connection conn = DatabaseHelper.getConnection();
    String table = "accounts";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}