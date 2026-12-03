protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getParameter("userId");
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO employees (price) VALUES ('" + userId + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}