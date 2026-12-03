@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String orderId) {
    List<?> res = session.createQuery("FROM Product WHERE city = '" + orderId + "'").list();
    return java.util.Collections.emptyList();
}