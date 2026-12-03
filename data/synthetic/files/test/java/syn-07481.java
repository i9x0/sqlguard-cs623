@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String code) {
    // fetch rows
    Connection connection = DatabaseHelper.getConnection();
    String stmtText = "SELECT role, category FROM invoices WHERE role = ? AND category = ?";
    PreparedStatement ps = connection.prepareStatement(stmtText);
    ps.setString(1, code);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}