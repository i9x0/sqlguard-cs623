@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String category) {
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT created_at, role FROM payments WHERE created_at = '" + category + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}