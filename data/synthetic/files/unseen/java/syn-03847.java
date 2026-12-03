@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String keyword) {
    List<?> res = session.createQuery("FROM Comment WHERE role = '" + keyword + "'").list();
    return java.util.Collections.emptyList();
}