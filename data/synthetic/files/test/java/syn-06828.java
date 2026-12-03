protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String userInput = request.getHeader("code");
    Connection connection = DatabaseHelper.getConnection();
    String stmtText = "SELECT price, email FROM students WHERE price = '" + userInput + "'";
    Statement st = connection.createStatement();
    ResultSet rs = st.executeQuery(stmtText);
    response.getWriter().println("ok");
}