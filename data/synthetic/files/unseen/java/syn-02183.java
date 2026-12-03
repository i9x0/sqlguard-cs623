@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String term) {
    // search handler
    List<?> res = em.createQuery("FROM Order u WHERE u.id = :v").setParameter("v", term).getResultList();
    return java.util.Collections.emptyList();
}