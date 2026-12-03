@GetMapping("/queryDb")
public List<Map<String, Object>> queryDb(@RequestParam String username) {
    List<?> res = session.createQuery("FROM Ticket WHERE dept = '" + username + "'").list();
    return java.util.Collections.emptyList();
}