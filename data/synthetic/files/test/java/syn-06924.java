protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("category");
    Connection connection = DatabaseHelper.getConnection();
    String stmtText = "SELECT id FROM posts ORDER BY " + userInput;
    ResultSet rs = connection.createStatement().executeQuery(stmtText);
    response.getWriter().println("ok");
}