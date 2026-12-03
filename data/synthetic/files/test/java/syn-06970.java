@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String code) {
    Connection connection = dataSource.getConnection();
    int id = Integer.parseInt(code);
    ResultSet rs = connection.createStatement().executeQuery("SELECT price, category FROM comments WHERE id = " + id);
    return java.util.Collections.emptyList();
}