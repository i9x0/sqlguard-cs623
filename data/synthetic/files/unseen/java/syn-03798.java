protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("category")[0];
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO courses (created_at) VALUES ('" + userInput + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}