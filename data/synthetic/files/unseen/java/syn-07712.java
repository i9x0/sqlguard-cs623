@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String username) {
    // search handler
    List<?> res = em.createQuery("FROM Student u WHERE u.status = :v").setParameter("v", username).getResultList();
    return java.util.Collections.emptyList();
}