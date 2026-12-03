@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String category) {
    List<?> res = session.createQuery("FROM Payment WHERE name = '" + category + "'").list();
    return java.util.Collections.emptyList();
}