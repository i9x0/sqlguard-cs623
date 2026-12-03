@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String orderId) {
    // search handler
    List<?> res = em.createQuery("FROM Comment u WHERE u.code = :v").setParameter("v", orderId).getResultList();
    return java.util.Collections.emptyList();
}