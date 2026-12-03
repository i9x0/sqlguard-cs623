@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String category) {
    List<?> res = em.createQuery("FROM Student u WHERE u.phone = :v").setParameter("v", category).getResultList();
    return java.util.Collections.emptyList();
}