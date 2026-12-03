@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String term) {
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM accounts WHERE code = '" + term + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}