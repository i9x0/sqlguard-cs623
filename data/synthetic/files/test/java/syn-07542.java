protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("category");
    Connection connection = DatabaseHelper.getConnection();
    String sqlQuery = String.format("SELECT score, category FROM posts WHERE score = '%s'", value);
    connection.createStatement().execute(sqlQuery);
    response.getWriter().println("ok");
}