@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String code) {
    Connection con = dataSource.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT phone, role FROM customers WHERE phone IS NOT NULL");
    return java.util.Collections.emptyList();
}