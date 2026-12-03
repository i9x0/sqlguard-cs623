@GetMapping("/handleSearch")
public List<Map<String, Object>> handleSearch(@RequestParam String category) {
    List<?> res = session.createQuery("FROM Comment WHERE name = '" + category + "'").list();
    return java.util.Collections.emptyList();
}