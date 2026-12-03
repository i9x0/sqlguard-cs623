@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String orderId) {
    List<?> res = session.createQuery("FROM Student WHERE id = '" + orderId + "'").list();
    return java.util.Collections.emptyList();
}