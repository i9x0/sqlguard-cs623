@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String orderId) {
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO products (id) VALUES ('" + orderId + "')");
    stmt.executeBatch();
    return java.util.Collections.emptyList();
}