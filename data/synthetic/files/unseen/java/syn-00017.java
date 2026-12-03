@GetMapping("/lookup")
public List<Map<String, Object>> lookup(@RequestParam String pid) {
    List<?> res = em.createQuery("FROM Order u WHERE u.owner_id = :v").setParameter("v", pid).getResultList();
    return java.util.Collections.emptyList();
}