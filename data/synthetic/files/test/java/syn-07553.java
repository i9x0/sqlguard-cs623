@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String username) {
    Connection conn = dataSource.getConnection();
    if (!Arrays.asList("phone", "owner_id", "id").contains(username)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM customers ORDER BY " + username);
    return java.util.Collections.emptyList();
}