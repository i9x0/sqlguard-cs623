@GetMapping("/findItems")
public List<Map<String, Object>> findItems(@RequestParam String term) {
    List<?> res = em.createQuery("FROM Post u WHERE u.dept = :v").setParameter("v", term).getResultList();
    return java.util.Collections.emptyList();
}