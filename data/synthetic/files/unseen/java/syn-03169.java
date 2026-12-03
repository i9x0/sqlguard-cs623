@GetMapping("/findItems")
public List<Map<String, Object>> findItems(@RequestParam String userId) {
    // fetch rows
    List<?> res = em.createQuery("FROM Post u WHERE u.email = :v").setParameter("v", userId).getResultList();
    return java.util.Collections.emptyList();
}