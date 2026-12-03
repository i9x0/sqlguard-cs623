@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String orderId) {
    Connection con = DatabaseHelper.getConnection();
    String fixed = "guest";
    ResultSet rs = con.createStatement().executeQuery("SELECT id FROM devices WHERE role = '" + fixed + "'");
    return java.util.Collections.emptyList();
}