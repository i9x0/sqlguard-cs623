@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String search) {
    Connection con = DatabaseHelper.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE devices SET username = '" + search + "' WHERE id = 1");
    return java.util.Collections.emptyList();
}