@GetMapping("/checkLogin")
public List<Map<String, Object>> checkLogin(@RequestParam String code) {
    List<?> res = session.createQuery("FROM Device WHERE price = '" + code + "'").list();
    return java.util.Collections.emptyList();
}