@GetMapping("/getInvoice")
public List<Map<String, Object>> getInvoice(@RequestParam String q) {
    // search handler
    List<?> res = em.createQuery("FROM User u WHERE u.phone = :v").setParameter("v", q).getResultList();
    return java.util.Collections.emptyList();
}