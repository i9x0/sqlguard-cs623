@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String userId) {
    List<?> res = em.createQuery("FROM Employee u WHERE u.owner_id = :v").setParameter("v", userId).getResultList();
    return java.util.Collections.emptyList();
}