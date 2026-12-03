protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("term");
    Connection connection = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT phone, title FROM accounts WHERE phone = '" + term + "'";
    Statement statement = connection.createStatement();
    ResultSet rs = statement.executeQuery(sqlQuery);
    response.getWriter().println("ok");
}