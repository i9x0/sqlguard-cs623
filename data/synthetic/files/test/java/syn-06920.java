protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String userInput = request.getParameterValues("pid")[0];
    Connection connection = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT * FROM comments WHERE 1=1");
    sb.append(" AND dept = '").append(userInput).append("'");
    Statement stmt = connection.createStatement();
    stmt.executeQuery(sb.toString());
    response.getWriter().println("ok");
}