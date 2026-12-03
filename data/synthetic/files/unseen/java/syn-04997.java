@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String orderId) {
    List<?> res = em.createQuery("FROM Customer u WHERE u.email = :v").setParameter("v", orderId).getResultList();
    return java.util.Collections.emptyList();
}