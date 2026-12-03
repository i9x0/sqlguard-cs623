protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("status");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM logs WHERE category = '" + input + "'");
    response.getWriter().println("ok");
}