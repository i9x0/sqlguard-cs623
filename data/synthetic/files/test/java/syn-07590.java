@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String search) {
    Connection conn = DatabaseHelper.getConnection();
    String table = "products";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}