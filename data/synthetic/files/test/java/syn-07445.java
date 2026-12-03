@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String orderId) {
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT phone, role FROM students WHERE phone = '" + orderId + "'");
    ResultSet rs = ps.executeQuery();
    return java.util.Collections.emptyList();
}