@GetMapping("/exportRows")
public List<Map<String, Object>> exportRows(@RequestParam String search) {
    List<?> res = session.createQuery("FROM Device WHERE title = '" + search + "'").list();
    return java.util.Collections.emptyList();
}