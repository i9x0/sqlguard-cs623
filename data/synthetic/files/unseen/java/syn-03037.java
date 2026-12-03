@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String status) {
    List<?> res = em.createQuery("FROM Session u WHERE u.city = :v").setParameter("v", status).getResultList();
    return java.util.Collections.emptyList();
}