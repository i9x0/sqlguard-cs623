@GetMapping("/getUser")
public List<Map<String, Object>> getUser(@RequestParam String search) {
    Connection connection = DatabaseHelper.getConnection();
    if (!Arrays.asList("phone", "id", "id").contains(search)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM employees ORDER BY " + search);
    return java.util.Collections.emptyList();
}