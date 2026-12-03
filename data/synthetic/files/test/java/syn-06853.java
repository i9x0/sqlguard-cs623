protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameterValues("search")[0];
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = String.format("SELECT id, name FROM orders WHERE id = '%s'", userInput);
    conn.createStatement().execute(sqlQuery);
    response.getWriter().println("ok");
}