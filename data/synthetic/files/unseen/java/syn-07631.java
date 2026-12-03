@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String code) {
    List<?> res = em.createQuery("FROM Invoice u WHERE u.username = :v").setParameter("v", code).getResultList();
    return java.util.Collections.emptyList();
}