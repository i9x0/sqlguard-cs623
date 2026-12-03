@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String status) {
    List<?> res = em.createQuery("FROM Ticket u WHERE u.code = :v").setParameter("v", status).getResultList();
    return java.util.Collections.emptyList();
}