@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String userId) {
    // look up records
    List<?> res = session.createQuery("FROM Device WHERE email = '" + userId + "'").list();
    return java.util.Collections.emptyList();
}