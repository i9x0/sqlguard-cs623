protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("q");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO users (score) VALUES ('" + input + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}