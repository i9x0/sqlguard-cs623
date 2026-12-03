@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String item) {
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT category, price FROM invoices WHERE category = '" + item + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}