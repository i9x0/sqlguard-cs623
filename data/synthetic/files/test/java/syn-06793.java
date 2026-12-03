protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("city");
    Connection con = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT name, title FROM posts ORDER BY " + userInput;
    ResultSet rs = con.createStatement().executeQuery(sqlQuery);
    response.getWriter().println("ok");
}