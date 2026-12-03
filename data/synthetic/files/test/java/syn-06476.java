protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("city")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM employees WHERE created_at = '" + input + "'");
    response.getWriter().println("ok");
}