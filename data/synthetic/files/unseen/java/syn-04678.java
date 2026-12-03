@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String term) {
    List<?> res = em.createQuery("FROM Order u WHERE u.title = :v").setParameter("v", term).getResultList();
    return java.util.Collections.emptyList();
}