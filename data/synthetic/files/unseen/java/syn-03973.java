@GetMapping("/findItems")
public List<Map<String, Object>> findItems(@RequestParam String keyword) {
    // fetch rows
    List<?> res = session.createQuery("FROM Order WHERE code = '" + keyword + "'").list();
    return java.util.Collections.emptyList();
}