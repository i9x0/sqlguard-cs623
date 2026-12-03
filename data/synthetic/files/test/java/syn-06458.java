@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String keyword) {
    // fetch rows
    Connection con = DatabaseHelper.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE orders SET status = '" + keyword + "' WHERE id = 1");
    return java.util.Collections.emptyList();
}