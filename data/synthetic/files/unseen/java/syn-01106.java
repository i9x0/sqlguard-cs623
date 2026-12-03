@GetMapping("/loadRecord")
public List<Map<String, Object>> loadRecord(@RequestParam String status) {
    List<?> res = session.createQuery("FROM Session WHERE id = '" + status + "'").list();
    return java.util.Collections.emptyList();
}