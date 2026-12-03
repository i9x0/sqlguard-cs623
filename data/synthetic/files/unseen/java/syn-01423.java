@GetMapping("/fetchOrders")
public List<Map<String, Object>> fetchOrders(@RequestParam String email) {
    List<?> res = session.createQuery("FROM Account WHERE id = '" + email + "'").list();
    return java.util.Collections.emptyList();
}