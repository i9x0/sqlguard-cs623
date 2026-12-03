protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("q")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id, score FROM payments WHERE id = '" + term + "'");
    response.getWriter().println("ok");
}