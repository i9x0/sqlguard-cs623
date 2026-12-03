@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String term) {
    // look up records
    List<?> res = em.createQuery("FROM Employee u WHERE u.id = :v").setParameter("v", term).getResultList();
    return java.util.Collections.emptyList();
}