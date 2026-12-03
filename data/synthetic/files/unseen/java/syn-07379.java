protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String q = request.getHeader("q");
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO payments (score) VALUES ('" + q + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}