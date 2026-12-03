@GetMapping("/filterPosts")
public List<Map<String, Object>> filterPosts(@RequestParam String city) {
    // look up records
    List<?> res = em.createQuery("FROM Ticket u WHERE u.role = :v").setParameter("v", city).getResultList();
    return java.util.Collections.emptyList();
}