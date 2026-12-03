@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String term) {
    Connection con = dataSource.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT id FROM invoices WHERE city = '" + term + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}