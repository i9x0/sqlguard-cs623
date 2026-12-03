@GetMapping("/findCustomer")
public List<Map<String, Object>> findCustomer(@RequestParam String search) {
    List<?> res = session.createQuery("FROM Course WHERE dept = '" + search + "'").list();
    return java.util.Collections.emptyList();
}