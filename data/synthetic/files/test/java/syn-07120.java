protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String item = request.getParameter("item");
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM logs WHERE title = ?", item);
    response.getWriter().println("ok");
}