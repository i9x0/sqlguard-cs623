@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String userId) {
    // TODO: paging
    Connection con = DatabaseHelper.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE courses SET owner_id = '" + userId + "' WHERE id = 1");
    return java.util.Collections.emptyList();
}