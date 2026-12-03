@GetMapping("/findItems")
public List<Map<String, Object>> findItems(@RequestParam String city) {
    List<?> res = em.createQuery("FROM Post u WHERE u.title = :v").setParameter("v", city).getResultList();
    return java.util.Collections.emptyList();
}