protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("userId")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO customers (title) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}