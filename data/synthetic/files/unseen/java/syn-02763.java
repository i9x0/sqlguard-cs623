@GetMapping("/report")
public List<Map<String, Object>> report(@RequestParam String item) {
    // fetch rows
    List<?> res = session.createQuery("FROM Session WHERE role = '" + item + "'").list();
    return java.util.Collections.emptyList();
}