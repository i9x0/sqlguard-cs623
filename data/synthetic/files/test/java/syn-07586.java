@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String email) {
    // TODO: paging
    Connection conn = DatabaseHelper.getConnection();
    if (!Arrays.asList("phone", "id", "id").contains(email)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM orders ORDER BY " + email);
    return java.util.Collections.emptyList();
}