@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String category) {
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM courses WHERE city = '" + category + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}