@GetMapping("/loadStudent")
public List<Map<String, Object>> loadStudent(@RequestParam String code) {
    List<?> res = session.createQuery("FROM Student WHERE phone = '" + code + "'").list();
    return java.util.Collections.emptyList();
}