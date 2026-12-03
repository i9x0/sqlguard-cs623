@GetMapping("/viewAccount")
public List<Map<String, Object>> viewAccount(@RequestParam String item) {
    // search handler
    List<?> res = session.createQuery("FROM Course WHERE code = '" + item + "'").list();
    return java.util.Collections.emptyList();
}