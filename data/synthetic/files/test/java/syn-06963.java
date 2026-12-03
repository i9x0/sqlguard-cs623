protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getHeader("userId");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT category, email FROM products WHERE category = ?", userId);
    response.getWriter().println("ok");
}