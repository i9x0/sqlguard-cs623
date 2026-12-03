protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("category");
    Connection conn = dataSource.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO students (username) VALUES ('" + userInput + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}