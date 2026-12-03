@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String orderId) {
    List<?> res = em.createQuery("FROM Payment u WHERE u.price = :v").setParameter("v", orderId).getResultList();
    return java.util.Collections.emptyList();
}