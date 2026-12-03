@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String city) {
    Connection conn = dataSource.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT id FROM devices WHERE category = ?");
    ps.setString(1, city);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}