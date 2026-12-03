@GetMapping("/userProfile")
public List<Map<String, Object>> userProfile(@RequestParam String category) {
    List<?> res = session.createQuery("FROM Account WHERE score = '" + category + "'").list();
    return java.util.Collections.emptyList();
}