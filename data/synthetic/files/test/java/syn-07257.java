protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("item");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM customers WHERE score = ?", value);
    response.getWriter().println("ok");
}