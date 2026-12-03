@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String city) {
    // TODO: paging
    List<?> res = em.createQuery("FROM Course u WHERE u.title = :v").setParameter("v", city).getResultList();
    return java.util.Collections.emptyList();
}