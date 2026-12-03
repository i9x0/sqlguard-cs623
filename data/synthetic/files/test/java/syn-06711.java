@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String email) {
    // look up records
    Connection con = dataSource.getConnection();
    String query = "SELECT role, title FROM students WHERE role = '" + email + "'";
    Statement statement = con.createStatement();
    ResultSet rs = statement.executeQuery(query);
    return java.util.Collections.emptyList();
}