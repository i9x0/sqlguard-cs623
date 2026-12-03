protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("uid");
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO orders (score) VALUES ('" + input + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}