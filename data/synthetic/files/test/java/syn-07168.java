@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String email) {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    String table = "students";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}