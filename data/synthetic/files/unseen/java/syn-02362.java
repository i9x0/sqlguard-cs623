@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String search) {
    List<?> res = session.createQuery("FROM Session WHERE category = '" + search + "'").list();
    return java.util.Collections.emptyList();
}