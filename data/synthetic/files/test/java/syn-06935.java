protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("email");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM orders WHERE phone = ?", userInput);
    response.getWriter().println("ok");
}