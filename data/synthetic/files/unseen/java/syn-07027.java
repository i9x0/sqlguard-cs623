@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String city) {
    List<?> res = em.createQuery("FROM Device u WHERE u.id = :v").setParameter("v", city).getResultList();
    return java.util.Collections.emptyList();
}