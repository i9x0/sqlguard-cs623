@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String uid) {
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE name = '" + uid + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}