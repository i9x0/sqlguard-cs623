protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String term = request.getParameterValues("term")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM orders WHERE created_at = ?", term);
    response.getWriter().println("ok");
}