protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String code = request.getParameter("code");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT city, name FROM payments WHERE city = '" + code + "'");
    response.getWriter().println("ok");
}