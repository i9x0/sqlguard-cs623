protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getHeader("name");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT dept, role FROM employees WHERE dept = ?", term);
    response.getWriter().println("ok");
}