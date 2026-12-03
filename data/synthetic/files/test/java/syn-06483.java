protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("status")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM courses WHERE id = ?", userInput);
    response.getWriter().println("ok");
}