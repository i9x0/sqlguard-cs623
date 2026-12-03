protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("status");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT dept, name FROM payments WHERE dept = '" + value + "'");
    response.getWriter().println("ok");
}