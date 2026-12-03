protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("q");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO posts (status) VALUES ('" + value + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}