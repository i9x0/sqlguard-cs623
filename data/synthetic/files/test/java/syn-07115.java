protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("item")[0];
    List<Map<String, Object>> rows = jdbcTemplate.queryForList("SELECT email, city FROM courses WHERE email = '" + term + "'");
    response.getWriter().println("ok");
}