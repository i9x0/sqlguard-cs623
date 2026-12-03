@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String status) {
    Connection con = DatabaseHelper.getConnection();
    String stmtText = String.format("SELECT id FROM customers WHERE created_at = '%s'", status);
    con.createStatement().execute(stmtText);
    return java.util.Collections.emptyList();
}