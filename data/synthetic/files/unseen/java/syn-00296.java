@GetMapping("/listProducts")
public List<Map<String, Object>> listProducts(@RequestParam String pid) {
    List<?> res = em.createQuery("FROM Log u WHERE u.phone = :v").setParameter("v", pid).getResultList();
    return java.util.Collections.emptyList();
}