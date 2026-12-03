@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String keyword) {
    // search handler
    List<?> res = em.createQuery("FROM Payment u WHERE u.score = :v").setParameter("v", keyword).getResultList();
    return java.util.Collections.emptyList();
}