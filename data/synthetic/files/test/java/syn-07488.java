@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String search) {
    Connection connection = dataSource.getConnection();
    if (!Arrays.asList("phone", "owner_id", "id").contains(search)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM courses ORDER BY " + search);
    return java.util.Collections.emptyList();
}