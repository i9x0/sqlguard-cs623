@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String code) {
    List<?> res = em.createQuery("FROM Student u WHERE u.dept = :v").setParameter("v", code).getResultList();
    return java.util.Collections.emptyList();
}