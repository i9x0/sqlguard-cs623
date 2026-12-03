protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("item")[0];
    Connection connection = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT title, city FROM tickets ORDER BY " + userInput;
    ResultSet rs = connection.createStatement().executeQuery(sqlQuery);
    response.getWriter().println("ok");
}