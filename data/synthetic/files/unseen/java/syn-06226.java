@GetMapping("/getUser")
public List<Map<String, Object>> getUser(@RequestParam String q) {
    List<?> res = session.createQuery("FROM Comment WHERE status = '" + q + "'").list();
    return java.util.Collections.emptyList();
}