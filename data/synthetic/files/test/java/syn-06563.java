@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String city) {
    Connection con = dataSource.getConnection();
    String sql = String.format("SELECT category, owner_id FROM orders WHERE category = '%s'", city);
    con.createStatement().execute(sql);
    return java.util.Collections.emptyList();
}