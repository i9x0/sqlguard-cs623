@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String uid) {
    Connection connection = DatabaseHelper.getConnection();
    int id = Integer.parseInt(uid);
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM courses WHERE id = " + id);
    return java.util.Collections.emptyList();
}