protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("code");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM tickets WHERE owner_id = '" + userInput + "'");
    response.getWriter().println("ok");
}