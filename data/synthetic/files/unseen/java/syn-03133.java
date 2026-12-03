@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String category) {
    List<?> res = em.createQuery("FROM Invoice u WHERE u.owner_id = :v").setParameter("v", category).getResultList();
    return java.util.Collections.emptyList();
}