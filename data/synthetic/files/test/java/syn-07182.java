@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String name) {
    Connection connection = dataSource.getConnection();
    String table = "orders";
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}