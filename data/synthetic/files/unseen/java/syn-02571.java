@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String keyword) {
    List<?> res = session.createQuery("FROM User WHERE category = '" + keyword + "'").list();
    return java.util.Collections.emptyList();
}