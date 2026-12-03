protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("q");
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT category, score FROM accounts WHERE category = '" + userInput + "'";
    Statement statement = conn.createStatement();
    ResultSet rs = statement.executeQuery(sqlQuery);
    response.getWriter().println("ok");
}