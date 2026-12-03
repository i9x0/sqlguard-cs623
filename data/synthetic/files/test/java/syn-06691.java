protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("username");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM orders WHERE price = ?", value);
    response.getWriter().println("ok");
}