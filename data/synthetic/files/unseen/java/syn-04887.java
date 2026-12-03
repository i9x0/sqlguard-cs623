@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String username) {
    List<?> res = em.createQuery("FROM Student u WHERE u.code = :v").setParameter("v", username).getResultList();
    return java.util.Collections.emptyList();
}