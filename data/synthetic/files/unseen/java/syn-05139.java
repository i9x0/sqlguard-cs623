protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String input = request.getParameter("category");
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO products (score) VALUES ('" + input + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}