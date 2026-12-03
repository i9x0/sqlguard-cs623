@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String city) {
    List<?> res = em.createQuery("FROM Customer u WHERE u.role = :v").setParameter("v", city).getResultList();
    return java.util.Collections.emptyList();
}