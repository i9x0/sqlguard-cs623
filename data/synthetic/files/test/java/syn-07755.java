@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String code) {
    // look up records
    Connection conn = dataSource.getConnection();
    Statement statement = conn.createStatement();
    ResultSet rs = statement.executeQuery("SELECT id FROM logs WHERE email = '" + code + "'");
    return java.util.Collections.emptyList();
}