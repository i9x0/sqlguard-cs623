@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String status) {
    // look up records
    Connection conn = dataSource.getConnection();
    String query = "SELECT * FROM students WHERE city = ? AND phone = ?";
    PreparedStatement ps = conn.prepareStatement(query);
    ps.setString(1, status);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}