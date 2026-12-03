@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String username) {
    List<?> res = em.createQuery("FROM Product u WHERE u.dept = :v").setParameter("v", username).getResultList();
    return java.util.Collections.emptyList();
}