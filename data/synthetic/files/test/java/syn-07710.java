@GetMapping("/search")
public List<Map<String, Object>> search(@RequestParam String pid) {
    Connection conn = dataSource.getConnection();
    if (!Arrays.asList("dept", "phone", "id").contains(pid)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT dept, phone FROM employees ORDER BY " + pid);
    return java.util.Collections.emptyList();
}