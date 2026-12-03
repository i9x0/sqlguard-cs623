protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String userInput = request.getHeader("name");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO tickets (score) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}