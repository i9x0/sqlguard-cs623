@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String pid) {
    List<?> res = em.createQuery("FROM Customer u WHERE u.code = :v").setParameter("v", pid).getResultList();
    return java.util.Collections.emptyList();
}