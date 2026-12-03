@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String code) {
    Connection connection = DatabaseHelper.getConnection();
    String sqlQuery = String.format("SELECT code, name FROM sessions WHERE code = '%s'", code);
    connection.createStatement().execute(sqlQuery);
    return java.util.Collections.emptyList();
}