protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("pid");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT * FROM logs WHERE id = ?", userInput);
    response.getWriter().println("ok");
}