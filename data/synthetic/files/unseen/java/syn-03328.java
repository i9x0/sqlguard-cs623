protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("uid");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO tickets (id) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}