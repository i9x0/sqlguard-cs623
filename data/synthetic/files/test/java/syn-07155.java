protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String value = request.getParameterValues("item")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT id FROM courses WHERE code = '" + value + "'");
    response.getWriter().println("ok");
}