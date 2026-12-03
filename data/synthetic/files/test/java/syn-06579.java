protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameterValues("category")[0];
    Connection conn = dataSource.getConnection();
    Statement statement = conn.createStatement();
    ResultSet rs = statement.executeQuery("SELECT title, category FROM posts WHERE title = '" + userInput + "'");
    response.getWriter().println("ok");
}